# Copyright (C) 2026 Mason 朱懿
"""图片识别链：图片 → OCR 文字 → 词条；目录扫描、路径分配与落盘由 flows.source_import 统一编排。

dsocr 把图片转成文字，aijsoner 把文字转成词条（内容不合格在同对话追问），
process_images 把两步串成一条链。
"""
import asyncio
import logging
import os
from typing import Any

from ..core.schema import EN_KEY, ZH_KEY, WordItem, new_item
from ..infra.log import elapsed, ui_log
from ..llm.client import ask_ai_notool, image_to_base64
from ..llm.prompts import get_prompt

from .json_retry import ask_json_with_retry

__all__ = [
    "IMAGE_CONCURRENCY", "MAX_ATTEMPTS", "aijsoner", "dsocr", "process_images",
]

_LOGGER = logging.getLogger(__name__)

# 同时处理的图片数，避免一次性发出过多请求
IMAGE_CONCURRENCY = 50
# 模型返回不合格时同一对话内追问的最大尝试次数（含首次）
MAX_ATTEMPTS = 3


async def dsocr(image_path: str) -> str:
    """传入一个图片路径，返回图片中的文字。记得await。

        Args:
            image_path: 待识别的图片文件路径。

        Returns:
            图片中识别出的文字；模型未返回内容时为空字符串。
    """
    # 读图是同步 IO，放线程里避免阻塞事件循环
    b64 = await asyncio.to_thread(image_to_base64, image_path)
    messages: list[dict[str, Any]] = [
        {"role": "system", "content": get_prompt("ocrer")},
        {"role": "user",
        "content": [
            {"type": "text", "text": "这张图片里有什么？"},
            {"type": "image_url",
            "image_url": {"url": f"data:image/jpeg;base64,{b64}"},
            },
        ],
        }
    ]
    answer = await ask_ai_notool(messages, reasoning_effort="low")
    return answer.content or ""


def _to_words(items: list[dict[str, Any]]) -> list[WordItem]:
    """把模型返回的 items 转成新词条；缺 en 或 zh 时抛 ValueError 触发同对话追问。

        Args:
            items: 模型返回的词条对象列表。

        Returns:
            未打分、未打标签的新词条列表；任一项缺 en 或 zh 时抛 ValueError。
    """
    words: list[WordItem] = []
    for index, item in enumerate(items, 1):
        en = str(item.get(EN_KEY) or "").strip()
        zh = str(item.get(ZH_KEY) or "").strip()
        if not en or not zh:
            raise ValueError(f"第 {index} 项缺少 en 或 zh")
        words.append(new_item(en, zh))
    return words


async def aijsoner(text: str) -> list[WordItem]:
    """把 OCR 文本或文本素材内容转成新词条列表（score 为 None），结构见 core/schema.py。

        Args:
            text: 待整理的原始文字（图片 OCR 文本或 txt/md 文本块）。

        Returns:
            新词条列表，每项的 score 与 tag 均为 None。
    """
    messages: list[dict[str, Any]] = [
        {"role": "system", "content": get_prompt("jsoner")},
        {"role": "user", "content": text}]
    return await ask_json_with_retry(
        messages, None, "词条整理", "en、zh", MAX_ATTEMPTS, parse=_to_words)


async def process_images(picpath: str) -> list[WordItem]:
    """识别一张图片并返回新词条（WordItem 列表，见 core/schema.py）。

        Args:
            picpath: 待识别的图片文件路径。

        Returns:
            该图片识别出的新词条列表。
    """
    ui_log("开始识别图片：%s", picpath)
    with elapsed(f"识别图片：{os.path.basename(picpath)}"):
        raw_word: str = await dsocr(picpath)
    _LOGGER.debug("图片 OCR 完成：%s（%d 字）", picpath, len(raw_word))
    ui_log("开始转为json：%s", picpath)
    # 新词条先标记为未打分（score 为 None），交给 flows.rank 统一打分，保持词条结构一致
    with elapsed(f"整理词条：{os.path.basename(picpath)}"):
        json_words: list[WordItem] = await aijsoner(raw_word)
    _LOGGER.debug("图片词条整理完成：%s（%d 条）", picpath, len(json_words))
    ui_log("%s 识别出 %d 条词条", picpath, len(json_words))
    return json_words
