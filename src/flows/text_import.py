# Copyright (C) 2026 Mason 朱懿
"""文本素材导入链：txt/md 原文 → 分块 → 调模型整理词条；整文件成功或整体失败。

文本按非结构化内容处理，不解析词表格式：读取时处理编码回退，按空行与 Markdown 标题
分块，每块复用图片链的 aijsoner，最后在文件内按 (en, zh) 去重保序。
"""
import asyncio
import logging
import os
import re

from ..core.schema import EN_KEY, ZH_KEY, WordItem
from ..infra.io import read_text_file
from ..infra.log import elapsed, ui_log

from .ocr import aijsoner

__all__ = [
    "TEXT_CHUNK_CHARS", "TEXT_CONCURRENCY", "process_text_file", "split_chunks",
]

_LOGGER = logging.getLogger(__name__)

# 单块文本目标字符数：过长会增加单次模型输出压力，过短会放大请求数
TEXT_CHUNK_CHARS = 3000
# 同时整理的文本文件数，与 IMAGE_CONCURRENCY 分开计数
TEXT_CONCURRENCY = 10
_HEADING_RE = re.compile(r"^\s*#")


def _split_blocks(text: str) -> list[str]:
    """把文本拆成空行或 Markdown 标题分隔的语义块。

        Args:
            text: 已统一换行符的原始文本。

        Returns:
            按出现顺序排列的非空文本块列表。
    """
    blocks: list[str] = []
    current: list[str] = []
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped:
            if current:
                blocks.append("\n".join(current))
                current = []
            continue
        if _HEADING_RE.match(line):
            if current:
                blocks.append("\n".join(current))
            current = [line]
            continue
        current.append(line)
    if current:
        blocks.append("\n".join(current))
    return blocks


def _hard_split(block: str, limit: int) -> list[str]:
    """把超过长度上限的单个文本块按换行、空格或硬截断切成块。

        Args:
            block: 待切分的文本块。
            limit: 单块最大字符数。

        Returns:
            按顺序排列的非空子块列表。
    """
    pieces: list[str] = []
    remaining = block
    while len(remaining) > limit:
        cut = remaining.rfind("\n", 0, limit + 1)
        if cut <= 0:
            cut = remaining.rfind(" ", 0, limit + 1)
        if cut <= 0:
            cut = limit
        piece = remaining[:cut].strip()
        if piece:
            pieces.append(piece)
        rest = remaining[cut:]
        if len(rest) == len(remaining):
            rest = remaining[limit:]
        remaining = rest.lstrip("\n ")
    if remaining.strip():
        pieces.append(remaining.strip())
    return pieces


def split_chunks(text: str, limit: int = TEXT_CHUNK_CHARS) -> list[str]:
    """把非结构化文本按语义块贪心合并并切成不超过长度上限的文本块。

        优先在空行与 Markdown 标题处切分；单块超长时再按换行/空格硬切，
        保证不产生空块且每块长度不超过 limit。

        Args:
            text: 待处理的原始文本。
            limit: 单块最大字符数，须为正整数。

        Returns:
            按原文顺序排列的文本块列表；空文本或纯空白文本返回空列表。

        Raises:
            ValueError: limit 不是正整数时抛出。
    """
    if limit <= 0:
        raise ValueError("limit 必须是正整数")
    normalized = text.replace("\r\n", "\n").replace("\r", "\n").strip()
    if not normalized:
        return []
    chunks: list[str] = []
    current = ""
    for block in _split_blocks(normalized):
        if len(block) > limit:
            if current:
                chunks.append(current)
                current = ""
            chunks.extend(_hard_split(block, limit))
            continue
        if not current:
            current = block
        elif _HEADING_RE.match(block):
            chunks.append(current)
            current = block
        elif len(current) + 2 + len(block) <= limit:
            current = f"{current}\n\n{block}"
        else:
            chunks.append(current)
            current = block
    if current:
        chunks.append(current)
    return chunks


def _dedupe_items(items: list[WordItem]) -> list[WordItem]:
    """按 (en, zh) 精确去重并保留首次出现的顺序。

        Args:
            items: 按块顺序拼接的词条列表。

        Returns:
            去重后的词条列表。
    """
    seen: set[tuple[str, str]] = set()
    result: list[WordItem] = []
    for item in items:
        key = (str(item[EN_KEY]), str(item[ZH_KEY]))
        if key in seen:
            continue
        seen.add(key)
        result.append(item)
    return result


async def process_text_file(text_path: str) -> list[WordItem]:
    """读取一个 txt/md 文件，分块整理并合并成该文件的词条列表。

        任一块重试后仍失败时整体抛 RuntimeError，调用方据此不写半截 json；
        空文本返回空列表；文件内按 (en, zh) 去重保序。

        Args:
            text_path: 待处理的 txt/md 文件路径。

        Returns:
            该文件整理出的新词条列表；空文本或没有可整理内容时返回空列表。

        Raises:
            OSError: 文本文件不可读时抛出。
            ValueError: 文本编码无法识别时抛出。
            RuntimeError: 任一块模型整理失败时抛出。
    """
    ui_log("开始整理文本：%s", text_path)
    text = await asyncio.to_thread(read_text_file, text_path)
    chunks = split_chunks(text)
    if not chunks:
        ui_log("文本为空，没有可整理的内容：%s", text_path, level=logging.WARNING)
        return []
    items: list[WordItem] = []
    with elapsed(f"整理文本：{os.path.basename(text_path)}"):
        for index, chunk in enumerate(chunks, 1):
            try:
                chunk_items = await aijsoner(chunk)
            except Exception as exc:
                raise RuntimeError(
                    f"{os.path.basename(text_path)} 第 {index}/{len(chunks)} 块整理失败：{exc}"
                ) from exc
            items.extend(chunk_items)
    result = _dedupe_items(items)
    _LOGGER.debug("文本词条整理完成：%s（%d 块，%d 条）",
                  text_path, len(chunks), len(result))
    ui_log("%s 整理出 %d 条词条", text_path, len(result))
    return result
