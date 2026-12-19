# Copyright (C) 2026 Mason 朱懿
"""写作表达整理：按页给未打标签的词条打标签并落盘，再按标签生成两列对照 md 与 PDF。"""
import asyncio
import html
import json
import logging
import os
import re
import time
from datetime import datetime
from typing import Any

from ..core.schema import (EN_KEY, TAG_KEY, TAG_VALUES, ZH_KEY, WordItem,
                           has_tag, normalize_tag)
from ..core.store import flatten_library, load_library, save_items
from ..infra.io import get_file_object, unique_path
from ..infra.log import task_context
from ..infra.paths import json_dir, md_dir
from ..infra.pdf import WRITING_STYLE_SHEET, md_to_pdf
from ..llm.prompts import get_prompt

from .json_retry import ask_json_with_retry

__all__ = [
    "MAX_ATTEMPTS", "PICK_CONCURRENCY",
    "build_markdown", "tag_library", "tag_page", "writing_to_pdf",
]

_LOGGER = logging.getLogger(__name__)

# 模型返回内容不合格时同一对话内追问的最大尝试次数（含首次）
MAX_ATTEMPTS = 3
# 同时进行的标签请求页数，太高容易触发接口限流
PICK_CONCURRENCY = 10

# 输出章节：both 同时进入两个章节，unimportant 不展示
_SECTIONS: tuple[tuple[str, tuple[str, ...]], ...] = (
    ("应用文", ("practical", "both")),
    ("读后续写", ("continuation", "both")),
)


def _parse_tag(value: Any) -> str:
    """把模型返回的标签规范成合法取值；不在允许集合内时抛 ValueError 触发追问重发。"""
    tag = normalize_tag(value)
    if tag not in TAG_VALUES:
        raise ValueError(f"无法解析的标签：{value!r}")
    return tag


async def tag_page(items: list[WordItem]) -> list[str]:
    """把一页词条（只含 en/zh，不含分数与已有标签）交给模型，返回等长顺序一致的标签列表。

    JSON 解析、条数校验、en 原文对应校验与不合格重发由 ask_json_with_retry 统一处理；
    这里只校验并规范化 tag，en/zh 始终使用本地词条，不信任模型回填。
    """
    payload: list[dict[str, str]] = [
        {EN_KEY: item[EN_KEY], ZH_KEY: item[ZH_KEY]} for item in items]
    messages: list[dict[str, Any]] = [
        {"role": "system", "content": get_prompt("writing_picker")},
        {"role": "user", "content": json.dumps(payload, ensure_ascii=False)},
    ]
    return await ask_json_with_retry(
        messages, len(items), "标签", "en、zh、tag", MAX_ATTEMPTS,
        parse=lambda results: [_parse_tag(res.get(TAG_KEY)) for res in results],
        expected_en=[item[EN_KEY] for item in items])


async def tag_library() -> list[WordItem]:
    """给 data/json 下每页未打标签的词条打一次标签并写回原文件，返回汇总后的全部词条。

    每页一组请求（页内未打标签的词条一起发），不对同一批词条多轮重复请求；
    已有合法标签的词条跳过，重复运行不重复付费。单页最终失败只打印并跳过，
    该页词条保持未打标签，下次运行自动补打。标签写回各自文件，不修改 en/zh/score。
    """
    started = time.perf_counter()
    directory = json_dir()
    groups = load_library(directory)
    if not groups:
        print(f"{directory} 下没有词条文件，请先识别图片")
        _LOGGER.warning("%s 下没有词条文件，请先识别图片", directory)
        return []
    total_items = sum(len(items) for _, items in groups)
    plans: list[tuple[int, list[int], list[WordItem]]] = []
    for file_index, (_, items) in enumerate(groups):
        indices = [i for i, item in enumerate(items) if not has_tag(item)]
        if indices:
            plans.append((file_index, indices, [items[i] for i in indices]))
    if not plans:
        print("所有词条都已打标签，无需重复请求模型")
        _LOGGER.info("所有词条都已打标签，无需重复请求模型")
        return flatten_library(groups)
    pending_total = sum(len(pending) for _, _, pending in plans)
    print(f"待打标签词条 {pending_total} 个（来自 {len(plans)} 个文件），"
          f"{total_items - pending_total} 个已有标签跳过")
    _LOGGER.info("待打标签词条 %d 个（来自 %d 个文件），%d 个已有标签跳过",
                 pending_total, len(plans), total_items - pending_total)
    semaphore = asyncio.Semaphore(PICK_CONCURRENCY)

    async def run(file_index: int, pending: list[WordItem]) -> list[str]:
        page = os.path.basename(groups[file_index][0])
        with task_context(f"标签 {page}"):
            async with semaphore:
                print(f"正在为 {page} 的 {len(pending)} 个词条打标签……")
                _LOGGER.debug("开始请求标签：%s（%d 个词条）", page, len(pending))
                return await tag_page(pending)

    results = await asyncio.gather(
        *(run(file_index, pending) for file_index, _, pending in plans),
        return_exceptions=True)
    failed_pages = 0
    tagged = 0
    for (file_index, indices, pending), result in zip(plans, results):
        path, items = groups[file_index]
        if isinstance(result, BaseException):
            print(f"标签请求失败，跳过：{path}：{result}")
            failed_pages += 1
            with task_context(f"标签 {os.path.basename(path)}"):
                _LOGGER.error("标签请求失败，跳过（%d 个词条）：%s",
                              len(pending), result, exc_info=result)
            continue
        for item_index, tag in zip(indices, result):
            items[item_index][TAG_KEY] = tag
        save_items(items, path)
        tagged += len(result)
        print(f"标签已写回：{path}")
        _LOGGER.info("标签已写回：%s（%d 条）", path, len(result))
    _LOGGER.info("标签流程完成：成功 %d/%d 页，写回 %d 条，失败 %d 页，耗时 %.2f 秒",
                 len(plans) - failed_pages, len(plans), tagged, failed_pages,
                 time.perf_counter() - started)
    return flatten_library(groups)


def _cell(value: Any) -> str:
    """把单元格文本转义成不会破坏 Markdown 表格与原始 HTML 的单行文本。"""
    text = re.sub(r"\s+", " ", str(value or "")).strip()
    text = html.escape(text, quote=False)
    return text.replace("|", "\\|")


def _table_lines(entries: list[WordItem]) -> list[str]:
    """生成四列表格：左两列是一列（中文左对齐、英文右对齐），右两列是同结构的另一列。"""
    lines = [
        "| 中文 | English | 中文 | English |",
        "| :--- | ---: | :--- | ---: |",
    ]
    for index in range(0, len(entries), 2):
        cells = [_cell(entries[index][ZH_KEY]), _cell(entries[index][EN_KEY])]
        if index + 1 < len(entries):
            cells.extend([_cell(entries[index + 1][ZH_KEY]),
                          _cell(entries[index + 1][EN_KEY])])
        else:
            cells.extend(["", ""])
        lines.append("| " + " | ".join(cells) + " |")
    return lines


def build_markdown(items: list[WordItem]) -> str:
    """把已打标签的词条整理成一份 md：应用文与读后续写各一个四列表格。

    both 同时进入两个章节，unimportant 不展示；同一章节内完全相同的 (en, zh) 去重；
    两个章节都没有可展示词条时返回空串，由调用方决定不落盘。
    """
    sections: list[str] = []
    for title, accepted in _SECTIONS:
        seen: set[tuple[str, str]] = set()
        entries: list[WordItem] = []
        for item in items:
            tag = normalize_tag(item.get(TAG_KEY))
            if tag not in accepted:
                continue
            key = (str(item.get(EN_KEY) or ""), str(item.get(ZH_KEY) or ""))
            if key in seen:
                continue
            seen.add(key)
            entries.append(item)
        if not entries:
            continue
        lines = [f"## {title}（{len(entries)} 条）", ""]
        lines.extend(_table_lines(entries))
        sections.append("\n".join(lines))
    if not sections:
        return ""
    return "# 高考英语写作表达整理\n\n" + "\n\n".join(sections) + "\n"


async def writing_to_pdf() -> tuple[str, str] | None:
    """给词条打标签并落盘，按标签生成两列对照 md 并转 PDF；无可整理内容时返回 None。"""
    started = time.perf_counter()
    items = await tag_library()
    if not items:
        _LOGGER.warning("词条库为空，跳过写作表达整理")
        return None
    text = build_markdown(items)
    if not text:
        print("没有可整理的写作表达（practical / continuation / both 均为空），未生成 md")
        _LOGGER.warning("没有可整理的写作表达：%s", json_dir())
        return None
    mdpath = unique_path(
        os.path.join(md_dir(), f"writing_{datetime.now():%Y%m%d_%H%M%S}.md"))
    with get_file_object(mdpath, "w") as datafile:
        datafile.write(text)
    print(f"写作表达整理 Markdown 已保存：{mdpath}")
    _LOGGER.info("写作表达整理 Markdown 已保存：%s", mdpath)
    # md_to_pdf 是同步阻塞调用，放进线程避免卡住事件循环
    pdfpath = await asyncio.to_thread(md_to_pdf, mdpath, WRITING_STYLE_SHEET)
    print(f"PDF 已生成：{pdfpath}")
    _LOGGER.info("写作表达整理完成：%s → %s（耗时 %.2f 秒）",
                 mdpath, pdfpath, time.perf_counter() - started)
    return mdpath, pdfpath
