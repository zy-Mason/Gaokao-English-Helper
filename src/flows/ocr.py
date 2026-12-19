# Copyright (C) 2026 Mason 朱懿
"""图片识别流程：图片 → 文字 → 词条 → 写入该图片同名的词条 json。

dsocr 把图片转成文字，aijsoner 把文字转成词条（内容不合格在同对话追问）；
process_images 把两步串成一条链，recognize_images 负责并发、跳过已有文件与落盘。
"""
import asyncio
import logging
import os
import time
from typing import Any

from ..core.schema import EN_KEY, ZH_KEY, WordItem, new_item
from ..core.store import load_library, save_items
from ..infra.io import find_images
from ..infra.log import task_context
from ..infra.paths import images_dir, item_json_path, json_dir
from ..llm.client import ask_ai_notool, image_to_base64
from ..llm.prompts import get_prompt

from .json_retry import ask_json_with_retry

__all__ = [
    "IMAGE_CONCURRENCY", "MAX_ATTEMPTS", "aijsoner", "dsocr",
    "process_images", "recognize_dir", "recognize_images",
]

_LOGGER = logging.getLogger(__name__)

# 同时处理的图片数，避免一次性发出过多请求
IMAGE_CONCURRENCY = 50
# 模型返回不合格时同一对话内追问的最大尝试次数（含首次）
MAX_ATTEMPTS = 3


async def dsocr(image_path: str) -> str:
    """传入一个图片路径，返回图片中的文字。记得await"""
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
    """把模型返回的 items 转成新词条；缺 en 或 zh 时抛 ValueError 触发同对话追问。"""
    words: list[WordItem] = []
    for index, item in enumerate(items, 1):
        en = str(item.get(EN_KEY) or "").strip()
        zh = str(item.get(ZH_KEY) or "").strip()
        if not en or not zh:
            raise ValueError(f"第 {index} 项缺少 en 或 zh")
        words.append(new_item(en, zh))
    return words


async def aijsoner(text: str) -> list[WordItem]:
    """把 OCR 文本转成新词条列表（score 为 None），结构见 core/schema.py"""
    messages: list[dict[str, Any]] = [
        {"role": "system", "content": get_prompt("jsoner")},
        {"role": "user", "content": text}]
    return await ask_json_with_retry(
        messages, None, "词条整理", "en、zh", MAX_ATTEMPTS, parse=_to_words)


async def process_images(picpath: str) -> list[WordItem]:
    """识别一张图片并返回新词条（WordItem 列表，见 core/schema.py）"""
    started = time.perf_counter()
    _LOGGER.debug("开始识别图片：%s", picpath)
    print(f"开始识别图片：{picpath}")
    raw_word: str = await dsocr(picpath)
    _LOGGER.debug("图片 OCR 完成：%s（%d 字）", picpath, len(raw_word))
    print(f"开始转为json：{picpath}")
    # 新词条先标记为未打分（score 为 None），交给 flows.rank 统一打分，保持词条结构一致
    json_words: list[WordItem] = await aijsoner(raw_word)
    _LOGGER.debug("图片词条整理完成：%s（%d 条，耗时 %.2f 秒）", picpath,
                  len(json_words), time.perf_counter() - started)
    print(f"{picpath} 识别出 {len(json_words)} 条词条")
    return json_words


def _target_paths(piclist: list[str], out_dir: str) -> dict[str, str]:
    """给每张图片分配一个互不冲突的词条文件路径，返回 {图片路径: json 路径}。

    文件名与图片同名（a.jpg → a.json）；同一目录里主名相同、后缀不同（a.jpg 与 a.png）
    时，按图片路径排序后一个接一个追加 _2、_3，保证一张图一个文件。
    """
    targets: dict[str, str] = {}
    taken: set[str] = set()
    for picpath in piclist:
        path = item_json_path(picpath, out_dir)
        base, ext = os.path.splitext(path)
        index = 2
        while path in taken:
            path = f"{base}_{index}{ext}"
            index += 1
        taken.add(path)
        targets[picpath] = path
    return targets


async def recognize_dir(image_dir: str, out_dir: str) -> int:
    """识别单个图片文件夹里的全部图片，每张图片写入它自己同名的 json。

    已存在同名 json 的图片直接跳过，不重复请求模型（想重新识别删掉该 json 即可）。
    每张图独立处理：传输故障由 SDK 重试（max_retries=2），内容不合格由
    aijsoner 在同一对话里追问；最终失败的图片跳过并打印，不影响其它图片。
    :return: 本次新写入的词条总数
    """
    started = time.perf_counter()
    piclist: list[str] = sorted(find_images(image_dir))  # 图片路径列表，排序保证命名稳定
    total = len(piclist)
    targets = _target_paths(piclist, out_dir)
    semaphore = asyncio.Semaphore(IMAGE_CONCURRENCY)

    async def recognize(index: int, picpath: str) -> int:
        jsonpath = targets[picpath]
        with task_context(f"识别 {index}/{total}"):
            # 一张图一个 json：已经识别过就直接跳过，既不覆盖也不重复付费
            if os.path.isfile(jsonpath):
                print(f"[{index}/{total}] 已存在词条文件，跳过：{picpath} → {jsonpath}")
                _LOGGER.debug("已存在词条文件，跳过：%s → %s", picpath, jsonpath)
                return 0
            async with semaphore:
                print(f"[{index}/{total}] 正在识别图片：{picpath}")
                _LOGGER.debug("开始识别图片：%s", picpath)
                json_words = await process_images(picpath)
            if not json_words:
                return 0
            # 识别完一张立即落盘到自己的 json；同步阻塞写入不会被其它协程打断，无需加锁
            save_items(json_words, jsonpath)
            print(f"[{index}/{total}] 已写入 {len(json_words)} 条词条：{jsonpath}")
            _LOGGER.debug("已写入 %d 条词条：%s", len(json_words), jsonpath)
            return len(json_words)

    # 多张图片并发识别，识别完一张立即落盘；失败的图片跳过，不拖累其它图片
    results = await asyncio.gather(
        *(recognize(index, picpath) for index, picpath in enumerate(piclist, 1)),
        return_exceptions=True)
    saved = 0
    failed = 0
    for (index, picpath), result in zip(enumerate(piclist, 1), results):
        if isinstance(result, BaseException):
            print(f"[{index}/{total}] 图片识别失败，跳过：{picpath}：{result}")
            failed += 1
            with task_context(f"识别 {index}/{total}"):
                _LOGGER.error("图片识别失败，跳过：%s：%s", picpath, result,
                              exc_info=result)
        else:
            saved += result
    _LOGGER.info("图片识别完成：目录=%s 共 %d 张，写入 %d 条词条，失败 %d 张，耗时 %.2f 秒",
                 image_dir, total, saved, failed, time.perf_counter() - started)
    return saved


async def recognize_images() -> str | None:
    """识别工作目录 images 下的全部图片，每张图片写入 data/json 下同名的 json。

    每张图片识别完就立即写入自己的文件；已存在同名 json 的图片跳过。
    识别结束后词条库里仍没有任何词条时返回 None，否则返回词条库目录 data/json
    （本次可能全部跳过，但已有词条可继续打分与写故事）。
    """
    image_dir = images_dir()
    out_dir = json_dir()
    print(f"识别图片目录：{image_dir} → {out_dir}（每张图片一个同名 json）")
    _LOGGER.info("识别图片目录：%s → %s", image_dir, out_dir)
    try:
        saved = await recognize_dir(image_dir, out_dir)
    except NotADirectoryError:
        print(f"images 目录不存在：{image_dir}")
        _LOGGER.warning("images 目录不存在：%s", image_dir)
        return None
    total_items = sum(len(items) for _, items in load_library(out_dir))
    if not total_items:
        print("没有识别出任何词条（images 为空或识别失败），未写入 json")
        _LOGGER.warning("没有识别出任何词条（images 为空或识别失败）：%s", out_dir)
        return None
    if saved:
        print(f"本次共 {saved} 条词条已写入：{out_dir}")
        _LOGGER.info("本次共 %d 条词条已写入：%s", saved, out_dir)
    else:
        print(f"没有新增词条（图片都已识别过），词条库仍有 {total_items} 条：{out_dir}")
        _LOGGER.info("没有新增词条（图片都已识别过），词条库仍有 %d 条：%s",
                     total_items, out_dir)
    return out_dir
