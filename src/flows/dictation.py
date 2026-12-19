# Copyright (C) 2026 Mason 朱懿
"""默写版生成：把故事里的加粗短语挖成横线（英文版），或换成中文并补横线（中文版）。"""
import asyncio
import json
import logging
import math
import os
import re
import time
from typing import Any

from ..core.schema import EN_KEY, ZH_KEY
from ..infra.io import get_file_object
from ..infra.log import task_context
from ..infra.paths import md_dir
from ..infra.pdf import md_to_pdf
from ..llm.prompts import get_prompt

from .json_retry import ask_json_with_retry

__all__ = [
    "BOLD_PATTERN", "MAX_ATTEMPTS", "MIN_UNDERLINE", "UNDERLINE_RATIO",
    "add_blanks", "dictation", "dictation_zh",
]

_LOGGER = logging.getLogger(__name__)

# 加粗片段（**...**），非贪婪匹配，逐个加横线
BOLD_PATTERN = re.compile(r"\*\*(.+?)\*\*")
# 横线长度与加粗部分可见字符数（不计空白）的比例，0.5 时大致是半个词长
UNDERLINE_RATIO = 0.5
# 横线的最短长度，保证很短的加粗词也有可写的空
MIN_UNDERLINE = 4
# 模型返回不合格时的最大尝试次数（含首次请求）
MAX_ATTEMPTS = 3


def _blank_length(english: str) -> int:
    """按英文原表达的可见字符数（不计空白）折算横线长度。"""
    length = len(re.sub(r"\s", "", english))
    return max(MIN_UNDERLINE, math.ceil(length * UNDERLINE_RATIO))


def add_blanks(text: str) -> str:
    """在每个加粗片段后面补上带序号的横线，返回处理后的文本。

    形如 **Crowds jammed the entrance** 1.___________to Voss Dynamics，
    横线长度随加粗部分长度变化，序号在全文内依次递增。
    """
    number = 0

    def replace(match: re.Match) -> str:
        nonlocal number
        number += 1
        underscores = _blank_length(match.group(1))
        return f"{match.group(0)} {number}.{'_' * underscores} "

    return BOLD_PATTERN.sub(replace, text)


def dictation(md_path: str) -> str:
    """给 md 里每个加粗英文后面加默写横线，落盘到 output/md，返回新 md 路径。

    :param md_path: 原始 md 路径，通常是 draft_story 生成的故事
    :return: 默写版 md 路径（原文件名加 _dictation 后缀，位于 output/md）
    """
    started = time.perf_counter()
    if not os.path.isfile(md_path):
        raise FileNotFoundError(f"文件不存在: {md_path}")

    with get_file_object(md_path, "r") as datafile:
        text = datafile.read()

    name, ext = os.path.splitext(os.path.basename(md_path))
    new_mdpath = os.path.join(md_dir(), f"{name}_dictation{ext}")
    with get_file_object(new_mdpath, "w") as datafile:
        datafile.write(add_blanks(text))
    print(f"默写版 Markdown 已保存：{new_mdpath}")
    _LOGGER.info("默写版 Markdown 已保存：%s（耗时 %.2f 秒）", new_mdpath,
                 time.perf_counter() - started)
    return new_mdpath


def _context_of(text: str, start: int, end: int) -> str:
    """取加粗片段所在段落作为翻译上下文：同一表达在不同语境下意思可能不同。"""
    left = text.rfind("\n\n", 0, start)
    left = 0 if left == -1 else left + 2
    right = text.find("\n\n", end)
    right = len(text) if right == -1 else right
    return text[left:right].strip()


def _bold_entries(text: str) -> list[tuple[str, str]]:
    """按出现顺序返回每个加粗片段的 (英文, 所在段落)。"""
    return [(match.group(1), _context_of(text, match.start(), match.end()))
            for match in BOLD_PATTERN.finditer(text)]


def _build_mapping(entries: list[tuple[str, str]],
                   items: list[dict[str, Any]]) -> dict[tuple[str, str], str]:
    """把模型返回的 items 按输入顺序组装成 {(英文, 段落): 中文}；缺译文时抛 ValueError。"""
    mapping: dict[tuple[str, str], str] = {}
    for index, (entry, item) in enumerate(zip(entries, items), 1):
        zh = str(item.get(ZH_KEY) or "").strip()
        if not zh:
            raise ValueError(f"第 {index} 项缺少中文译文")
        mapping[entry] = zh
    return mapping


async def _translate(entries: list[tuple[str, str]]) -> dict[tuple[str, str], str]:
    """把加粗片段连同所在段落交给模型翻译，返回 {(英文, 段落): 中文} 的映射。

    JSON 解析、条数校验、en 对应校验与不合格重发由 ask_json_with_retry 统一处理，
    _build_mapping 作为业务解析回调，缺译文时同样触发重发。
    """
    payload: list[dict[str, str]] = [
        {EN_KEY: english, "context": context} for english, context in entries]
    messages: list[dict[str, Any]] = [
        {"role": "system", "content": get_prompt("translator")},
        {"role": "user", "content": json.dumps(payload, ensure_ascii=False)},
    ]
    return await ask_json_with_retry(
        messages, len(entries), "翻译", "en、zh", MAX_ATTEMPTS,
        parse=lambda items: _build_mapping(entries, items),
        expected_en=[english for english, _ in entries])


def _add_zh_blanks(text: str, mapping: dict[tuple[str, str], str]) -> str:
    """把每个加粗英文换成中文译文，并在后面补上带序号的默写横线。

    形如 **Crowds jammed the entrance** → **人群挤满了入口** 1.___________，
    横线长度按英文原文折算，方便学生对着中文默写英文；译文按出现位置取，
    重复出现的短语各用自己那一段的译文。
    """
    entries = iter(_bold_entries(text))
    number = 0

    def replace(match: re.Match) -> str:
        nonlocal number
        number += 1
        english = match.group(1)
        return (f"**{mapping[next(entries)]}** "
                f"{number}.{'_' * _blank_length(english)} ")

    return BOLD_PATTERN.sub(replace, text)


async def dictation_zh(md_path: str) -> tuple[str, str]:
    """把 md 里每个加粗英文翻译成中文并补默写横线，落盘 output/md 与 output/pdf。

    :param md_path: 原始 md 路径，通常是 draft_story 生成的故事
    :return: (中文默写版 md 路径, pdf 路径)，文件名加 _dictation_zh 后缀
    """
    started = time.perf_counter()
    if not os.path.isfile(md_path):
        raise FileNotFoundError(f"文件不存在: {md_path}")

    with get_file_object(md_path, "r") as datafile:
        text = datafile.read()
    occurrences = _bold_entries(text)
    if not occurrences:
        _LOGGER.warning("md 里没有加粗英文，无法生成默写版：%s", md_path)
        raise ValueError(f"md 里没有加粗英文，无法生成默写版：{md_path}")
    # 同一个英文在不同语境下可能是不同意思（run 可以指竞选、经营、刊登），
    # 所以按 (英文, 所在段落) 去重，把段落一起交给模型分辨，而不是只按英文去重
    entries = list(dict.fromkeys(occurrences))

    print(f"共 {len(occurrences)} 个加粗片段（去重后 {len(entries)} 个），正在让模型翻译……")
    _LOGGER.info("开始翻译默写片段：%s 共 %d 个片段（去重后 %d 个）",
                 md_path, len(occurrences), len(entries))
    with task_context(f"翻译 {len(entries)} 条"):
        mapping = await _translate(entries)

    name, ext = os.path.splitext(os.path.basename(md_path))
    new_mdpath = os.path.join(md_dir(), f"{name}_dictation_zh{ext}")
    with get_file_object(new_mdpath, "w") as datafile:
        datafile.write(_add_zh_blanks(text, mapping))
    print(f"中文默写版 Markdown 已保存：{new_mdpath}")
    _LOGGER.info("中文默写版 Markdown 已保存：%s", new_mdpath)

    # md_to_pdf 是同步阻塞调用，放进线程避免卡住事件循环
    with task_context("PDF 1/1"):
        pdfpath = await asyncio.to_thread(md_to_pdf, new_mdpath)
    print(f"中文默写版 PDF 已生成：{pdfpath}")
    _LOGGER.info("中文默写版 PDF 已生成：%s", pdfpath)
    _LOGGER.info("中文默写版完成：片段 %d 条（去重后 %d 条），耗时 %.2f 秒",
                 len(occurrences), len(entries), time.perf_counter() - started)
    return new_mdpath, pdfpath
