# Copyright (C) 2026 Mason 朱懿
"""写作表达整理：按页给未打标签的词条打标签并落盘，再按标签生成两列对照 md 与 PDF。"""
import asyncio
import json
import logging
import os
import time
from datetime import datetime
from typing import Any

from ..core.render import markdown_table
from ..core.schema import (EN_KEY, TAG_KEY, ZH_KEY, WordItem, has_tag,
                           normalize_tag)
from ..core.store import flatten_library, load_library, save_items
from ..infra.io import get_file_object, unique_path
from ..infra.log import elapsed, task_context, timing_extra, ui_log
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

# 模型允许返回的标签；unimportant 由本地丢弃词条生成，不接受模型显式返回
_MODEL_TAGS: tuple[str, ...] = ("practical", "continuation", "both")


def _parse_tag(value: Any) -> str:
    """把模型返回的标签规范成允许取值；不在模型允许集合内时抛 ValueError 触发追问重发。

        Args:
            value: 模型返回的原始标签值。

        Returns:
            规范后的模型允许标签；不在允许集合内时抛 ValueError。
    """
    tag = normalize_tag(value)
    if tag not in _MODEL_TAGS:
        raise ValueError(f"无法解析的标签：{value!r}")
    return tag


def _en_key(value: Any) -> str:
    """按忽略首尾空白与大小写的方式匹配 en，与历史校验口径一致。

        Args:
            value: 待归一化的英文词条，可为 None。

        Returns:
            去首尾空白并转为小写的英文字符串，用于匹配。
    """
    return str(value or "").strip().casefold()


async def tag_page(items: list[WordItem]) -> list[str]:
    """把一页词条（只含 en/zh，不含分数与已有标签）交给模型，返回与输入等长顺序一致的标签列表。

        模型可以只输出有用的词条、不要求原样输出与顺序，也不输出 zh；被模型丢弃的
        词条在本地记为 unimportant，en/zh 始终使用本地词条，不信任模型回填。

        Args:
            items: 一页待打标签的词条（只含 en/zh）。

        Returns:
            与输入等长、顺序一致的标签列表；被模型丢弃的词条记为 unimportant。
    """
    payload: list[dict[str, str]] = [
        {EN_KEY: item[EN_KEY], ZH_KEY: item[ZH_KEY]} for item in items]
    messages: list[dict[str, Any]] = [
        {"role": "system", "content": get_prompt("writing_picker")},
        {"role": "user", "content": json.dumps(payload, ensure_ascii=False)},
    ]
    by_en: dict[str, list[int]] = {}
    for index, item in enumerate(items):
        by_en.setdefault(_en_key(item[EN_KEY]), []).append(index)

    def parse(results: list[dict[str, Any]]) -> list[str]:
        """校验模型返回的标签条目并按本地词条顺序回填标签。

            Args:
                results: 模型返回的标签条目列表。

            Returns:
                与输入 items 等长、顺序一致的标签列表；校验不通过时抛 ValueError。
        """
        if items and not results:
            raise ValueError("items 为空：请从输入词条中选出有用的词条，只有确实不重要的才可丢弃")
        chosen: dict[str, str] = {}
        for result in results:
            raw_en = result.get(EN_KEY)
            key = _en_key(raw_en)
            if key not in by_en:
                raise ValueError(f"返回的 en 不在输入词条范围内：{raw_en!r}")
            tag = _parse_tag(result.get(TAG_KEY))
            if key in chosen and chosen[key] != tag:
                raise ValueError(f"同一 en 返回了冲突的标签：{raw_en!r}")
            chosen[key] = tag
        tags = ["unimportant"] * len(items)
        for key, tag in chosen.items():
            for index in by_en[key]:
                tags[index] = tag
        return tags

    return await ask_json_with_retry(
        messages, None, "标签", "en、tag", MAX_ATTEMPTS, parse,
        reasoning_effort="max")


async def tag_library() -> list[WordItem]:
    """给 data/json 下每页未打标签的词条打一次标签并写回原文件，返回汇总后的全部词条。

        已有合法标签的词条跳过；单页最终失败只打印并跳过，该页词条保持未打标签，
        下次运行自动补打。标签写回各自文件，不修改 en/zh/score。

        Returns:
            汇总后的全部词条列表；词条库为空时返回空列表。
    """
    started = time.perf_counter()
    directory = json_dir()
    groups = load_library(directory)
    if not groups:
        ui_log("%s 下没有词条文件，请先识别图片", directory, level=logging.WARNING)
        return []
    total_items = sum(len(items) for _, items in groups)
    plans: list[tuple[int, list[int], list[WordItem]]] = []
    for file_index, (_, items) in enumerate(groups):
        indices = [i for i, item in enumerate(items) if not has_tag(item)]
        if indices:
            plans.append((file_index, indices, [items[i] for i in indices]))
    if not plans:
        ui_log("所有词条都已打标签，无需重复请求模型")
        return flatten_library(groups)
    pending_total = sum(len(pending) for _, _, pending in plans)
    ui_log("待打标签词条 %d 个（来自 %d 个文件），%d 个已有标签跳过",
           pending_total, len(plans), total_items - pending_total)
    semaphore = asyncio.Semaphore(PICK_CONCURRENCY)

    async def run(file_index: int, pending: list[WordItem]) -> list[str]:
        """并发执行一个文件的标签请求。

            Args:
                file_index: 该文件在 groups 中的下标。
                pending: 该文件内待打标签的词条列表。

            Returns:
                与 pending 等长、顺序一致的标签列表。
        """
        page = os.path.basename(groups[file_index][0])
        with task_context(f"标签 {page}"):
            async with semaphore:
                ui_log("正在为 %s 的 %d 个词条打标签……", page, len(pending))
                with elapsed(f"打标签：{page}"):
                    return await tag_page(pending)

    results = await asyncio.gather(
        *(run(file_index, pending) for file_index, _, pending in plans),
        return_exceptions=True)
    failed_pages = 0
    tagged = 0
    for (file_index, indices, pending), result in zip(plans, results):
        path, items = groups[file_index]
        if isinstance(result, BaseException):
            with task_context(f"标签 {os.path.basename(path)}"):
                ui_log("标签请求失败，跳过：%s：%s", path, result,
                       level=logging.ERROR, exc_info=result)
            failed_pages += 1
            continue
        if len(result) != len(indices):
            reason = f"返回 {len(result)} 个标签，与待打标签的 {len(indices)} 个词条不一致"
            with task_context(f"标签 {os.path.basename(path)}"):
                ui_log("标签请求失败，跳过：%s：%s", path, reason,
                       level=logging.ERROR)
            failed_pages += 1
            continue
        for item_index, tag in zip(indices, result):
            items[item_index][TAG_KEY] = tag
        save_items(items, path)
        tagged += len(result)
        ui_log("标签已写回：%s（%d 条）", path, len(result))
    _LOGGER.info("标签流程完成：成功 %d/%d 页，写回 %d 条，失败 %d 页，耗时 %.2f 秒",
                 len(plans) - failed_pages, len(plans), tagged, failed_pages,
                 time.perf_counter() - started, extra=timing_extra())
    return flatten_library(groups)


def build_markdown(items: list[WordItem]) -> str:
    """把已打标签的词条整理成一份 md：应用文与读后续写各一个四列表格。

        both 同时进入两个章节，unimportant 不展示；同一章节内完全相同的 (en, zh) 去重。

        Args:
            items: 已打标签的词条列表。

        Returns:
            含应用文与读后续写两个章节的 Markdown 文本；无可展示词条时返回空字符串。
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
        lines = [f"## {title}（{len(entries)} 条）", "",
                 markdown_table(entries)]
        sections.append("\n".join(lines))
    if not sections:
        return ""
    return "# 高考英语写作表达整理\n\n" + "\n\n".join(sections) + "\n"


async def writing_to_pdf() -> tuple[str, str] | None:
    """给词条打标签并落盘，按标签生成两列对照 md 并转 PDF；无可整理内容时返回 None。

        Returns:
            (写作表达 md 路径, pdf 路径) 二元组；词条库或可整理内容为空时返回 None。
    """
    started = time.perf_counter()
    items = await tag_library()
    if not items:
        _LOGGER.warning("词条库为空，跳过写作表达整理")
        return None
    text = build_markdown(items)
    if not text:
        ui_log("没有可整理的写作表达（practical / continuation / both 均为空），未生成 md",
               level=logging.WARNING)
        return None
    mdpath = unique_path(
        os.path.join(md_dir(), f"writing_{datetime.now():%Y%m%d_%H%M%S}.md"))
    with get_file_object(mdpath, "w") as datafile:
        datafile.write(text)
    ui_log("写作表达整理 Markdown 已保存：%s", mdpath)
    # md_to_pdf 是同步阻塞调用，放进线程避免卡住事件循环
    pdfpath = await asyncio.to_thread(md_to_pdf, mdpath, WRITING_STYLE_SHEET)
    _LOGGER.info("写作表达整理完成：%s → %s（耗时 %.2f 秒）",
                 mdpath, pdfpath, time.perf_counter() - started,
                 extra=timing_extra())
    return mdpath, pdfpath
