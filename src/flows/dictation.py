# Copyright (C) 2026 Mason 朱懿
"""默写版生成：从故事数据 json 读取纯故事原文，把加粗短语挖成横线（英文版），或换成中文并补横线（中文版）；支持逐篇与对 output/md 下全部故事批量生成。"""
import asyncio
import json
import logging
import math
import os
import re
import time
from typing import Any

from ..core.schema import EN_KEY, ITEMS_KEY, STORY_KEY, ZH_KEY, loads_object
from ..infra.io import find_story_mds, get_file_object
from ..infra.log import elapsed, task_context, timing_extra, ui_log
from ..infra.paths import md_dir, story_json_path
from ..infra.pdf import md_to_pdf
from ..llm.prompts import get_prompt

from .json_retry import ask_json_with_retry

__all__ = [
    "BOLD_PATTERN", "MAX_ATTEMPTS", "MIN_UNDERLINE", "UNDERLINE_RATIO",
    "add_blanks", "dictation", "dictation_all", "dictation_zh",
    "dictation_zh_all",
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
    """按英文原表达的可见字符数（不计空白）折算横线长度。

        Args:
            english: 加粗英文原文。

        Returns:
            按可见字符数折算且不小于 MIN_UNDERLINE 的横线长度。
    """
    length = len(re.sub(r"\s", "", english))
    return max(MIN_UNDERLINE, math.ceil(length * UNDERLINE_RATIO))


def add_blanks(text: str) -> str:
    """在每个加粗片段后面补上带序号的横线，返回处理后的文本。

        形如 **Crowds jammed the entrance** 1.___________to Voss Dynamics，
        横线长度随加粗部分长度变化，序号在全文内依次递增。

        Args:
            text: 含加粗片段的故事原文。

        Returns:
            每个加粗片段后追加递增序号与横线后的文本。
    """
    number = 0

    def replace(match: re.Match) -> str:
        """为单个加粗片段追加递增序号与横线。

            Args:
                match: 一个加粗片段的正则匹配对象。

            Returns:
                原加粗片段加上递增序号与折算长度横线后的文本。
        """
        nonlocal number
        number += 1
        underscores = _blank_length(match.group(1))
        return f"{match.group(0)} {number}.{'_' * underscores} "

    return BOLD_PATTERN.sub(replace, text)


def _load_story_json(md_path: str) -> dict[str, Any]:
    """读取故事同主名的数据 json，返回含纯故事原文与词汇清单的对象。

        缺失或格式无效时抛异常，不回退去解析末尾混有词汇表的 md，避免默写题泄露答案。

        Args:
            md_path: 故事 md 路径，用于派生同主名故事数据 json 路径。

        Returns:
            含 story 原文与 items 词汇清单的对象；文件缺失或结构无效时抛异常。
    """
    path = story_json_path(md_path)
    if not os.path.isfile(path):
        raise FileNotFoundError(f"故事数据文件不存在，请重新生成故事：{path}")
    with get_file_object(path, "r") as datafile:
        data = loads_object(datafile.read())
    story = data.get(STORY_KEY)
    if not isinstance(story, str) or not story.strip():
        raise ValueError(f"故事数据缺少有效的 {STORY_KEY} 原文：{path}")
    if not isinstance(data.get(ITEMS_KEY), list):
        raise ValueError(f"故事数据缺少 {ITEMS_KEY} 列表：{path}")
    return data


def dictation(md_path: str) -> str:
    """给故事原文里每个加粗英文后面加默写横线，落盘到 output/md，返回新 md 路径。

        Args:
            md_path: 故事 md 路径，用于派生同名故事数据 json 与默写版文件名。

        Returns:
            默写版 md 路径（原文件名加 _dictation 后缀，位于 output/md）。
    """
    started = time.perf_counter()
    if not os.path.isfile(md_path):
        raise FileNotFoundError(f"文件不存在: {md_path}")

    name, ext = os.path.splitext(os.path.basename(md_path))
    new_mdpath = os.path.join(md_dir(), f"{name}_dictation{ext}")
    with elapsed(f"英文默写：{os.path.basename(md_path)}"):
        # 直接读 json 里保存的纯故事原文，不解析混有词汇清单表格的 md
        text = _load_story_json(md_path)[STORY_KEY]
        with get_file_object(new_mdpath, "w") as datafile:
            datafile.write(add_blanks(text))
    ui_log("默写版 Markdown 已保存：%s（耗时 %.2f 秒）", new_mdpath,
           time.perf_counter() - started)
    return new_mdpath


async def dictation_all() -> list[tuple[str, str]]:
    """为 output/md 下所有故事生成英文默写版 md 并转 PDF，返回成功的 (md, pdf) 列表。

        逐篇调用 dictation 生成 md 后转 PDF；单篇失败只记录并跳过，不影响同批其他故事。

        Returns:
            成功生成的 (默写版 md 路径, pdf 路径) 列表；没有故事时返回空列表。
    """
    started = time.perf_counter()
    stories = find_story_mds()
    if not stories:
        ui_log("%s 下没有可生成英文默写版的故事，请先生成故事", md_dir(),
               level=logging.WARNING)
        return []
    total = len(stories)
    ui_log("开始为 %d 篇故事生成英文默写版……", total)
    results: list[tuple[str, str]] = []
    for index, md_path in enumerate(stories, 1):
        with task_context(f"英文默写 {index}/{total}"):
            try:
                new_mdpath = dictation(md_path)
                # md_to_pdf 是同步阻塞调用，放进线程避免卡住事件循环
                with task_context("PDF 1/1"):
                    pdfpath = await asyncio.to_thread(md_to_pdf, new_mdpath)
            except Exception as exc:
                ui_log("[%d/%d] 英文默写版生成失败，跳过：%s：%s",
                       index, total, md_path, exc,
                       level=logging.ERROR, exc_info=exc)
                continue
            results.append((new_mdpath, pdfpath))
    _LOGGER.info("英文默写版批量完成：成功 %d/%d 篇，耗时 %.2f 秒",
                 len(results), total, time.perf_counter() - started,
                 extra=timing_extra())
    return results


def _context_of(text: str, start: int, end: int) -> str:
    """取加粗片段所在段落作为翻译上下文：同一表达在不同语境下意思可能不同。

        Args:
            text: 故事原文。
            start: 加粗片段在 text 中的起始下标。
            end: 加粗片段在 text 中的结束下标。

        Returns:
            加粗片段所在段落（以空行分隔）去首尾空白后的文本。
    """
    left = text.rfind("\n\n", 0, start)
    left = 0 if left == -1 else left + 2
    right = text.find("\n\n", end)
    right = len(text) if right == -1 else right
    return text[left:right].strip()


def _bold_entries(text: str) -> list[tuple[str, str]]:
    """按出现顺序返回每个加粗片段的 (英文, 所在段落)。

        Args:
            text: 含加粗片段的故事原文。

        Returns:
            按出现顺序排列的 (英文, 所在段落) 列表。
    """
    return [(match.group(1), _context_of(text, match.start(), match.end()))
            for match in BOLD_PATTERN.finditer(text)]


def _build_mapping(entries: list[tuple[str, str]],
                   items: list[dict[str, Any]]) -> dict[tuple[str, str], str]:
    """把模型返回的 items 按输入顺序组装成 {(英文, 段落): 中文}；缺译文时抛 ValueError。

        Args:
            entries: 按输入顺序排列的 (英文, 所在段落) 序列。
            items: 模型返回的词条对象列表。

        Returns:
            以 (英文, 所在段落) 为键、中文译文为值的映射；某条缺译文时抛 ValueError。
    """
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

        Args:
            entries: 去重后的 (英文, 所在段落) 序列。

        Returns:
            以 (英文, 所在段落) 为键、中文译文为值的映射。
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


def _add_zh_blanks(text: str, translations: list[str]) -> str:
    """把每个加粗英文换成对应中文译文，并在后面补上带序号的默写横线。

        translations 按加粗出现顺序给出每条译文，横线长度按英文原文折算，
        方便学生对着中文默写英文。

        Args:
            text: 含加粗英文的故事原文。
            translations: 按加粗出现顺序给出的中文译文列表。

        Returns:
            把加粗英文替换为对应中文并追加带序号横线后的文本。
    """
    iterator = iter(translations)
    number = 0

    def replace(match: re.Match) -> str:
        """为单个加粗片段替换为中文译文并追加序号与横线。

            Args:
                match: 一个加粗片段的正则匹配对象。

            Returns:
                替换成下一条中文译文并追加递增序号与横线后的文本。
        """
        nonlocal number
        number += 1
        english = match.group(1)
        return (f"**{next(iterator)}** "
                f"{number}.{'_' * _blank_length(english)} ")

    return BOLD_PATTERN.sub(replace, text)


def _load_vocab_zh(items: Any,
                   occurrences: list[tuple[str, str]]) -> list[str] | None:
    """按加粗出现顺序从故事 json 的 items 返回中文译文；失效时返回 None 回退翻译。

        Args:
            items: 故事数据 json 中的词汇清单字段。
            occurrences: 正文中按出现顺序的 (英文, 所在段落) 列表。

        Returns:
            与 occurrences 一一对应的中文译文列表；清单缺失或校验失败时返回 None。
    """
    try:
        if not isinstance(items, list) or len(items) != len(occurrences):
            raise ValueError("词汇清单条数与正文加粗不一致")
        translations: list[str] = []
        for index, ((english, _), item) in enumerate(zip(occurrences, items), 1):
            if not isinstance(item, dict):
                raise ValueError(f"第 {index} 项不是对象")
            got_en = str(item.get(EN_KEY) or "").strip()
            if got_en.casefold() != english.strip().casefold():
                raise ValueError(f"第 {index} 项英文与正文加粗不一致")
            zh = str(item.get(ZH_KEY) or "").strip()
            if not zh:
                raise ValueError(f"第 {index} 项缺少中文译文")
            translations.append(zh)
    except (ValueError, KeyError, TypeError, AttributeError) as exc:
        _LOGGER.warning("词汇清单不可用，回退模型翻译：%s", exc)
        return None
    return translations


async def dictation_zh(md_path: str) -> tuple[str, str]:
    """把故事原文里每个加粗英文翻译成中文并补默写横线，落盘 output/md 与 output/pdf。

        从故事同名 json 读取纯故事原文与词汇清单，优先复用清单里逐处加粗的中文译文；
        清单缺失、损坏或与原文加粗序列对不上时，整体回退到模型翻译。

        Args:
            md_path: 故事 md 路径，用于派生同名故事数据 json 与默写版文件名。

        Returns:
            (中文默写版 md 路径, pdf 路径) 二元组；原文没有加粗时抛 ValueError。
    """
    started = time.perf_counter()
    if not os.path.isfile(md_path):
        raise FileNotFoundError(f"文件不存在: {md_path}")

    data = _load_story_json(md_path)
    text = data[STORY_KEY]
    occurrences = _bold_entries(text)
    if not occurrences:
        _LOGGER.warning("故事原文里没有加粗英文，无法生成默写版：%s", md_path)
        raise ValueError(f"故事原文里没有加粗英文，无法生成默写版：{md_path}")
    unique_count = len(dict.fromkeys(occurrences))
    vocab_zh = _load_vocab_zh(data[ITEMS_KEY], occurrences)
    if vocab_zh is not None:
        ui_log("已复用故事词汇清单的 %d 条中文译文：%s", len(vocab_zh),
               story_json_path(md_path))
        translations = vocab_zh
    else:
        # 同一个英文在不同语境下可能是不同意思（run 可以指竞选、经营、刊登），
        # 所以按 (英文, 所在段落) 去重，把段落一起交给模型分辨，而不是只按英文去重
        entries = list(dict.fromkeys(occurrences))
        ui_log("共 %d 个加粗片段（去重后 %d 个），正在让模型翻译……",
               len(occurrences), len(entries))
        with task_context(f"翻译 {len(entries)} 条"):
            with elapsed(f"翻译片段：{len(entries)} 条"):
                mapping = await _translate(entries)
        translations = [mapping[entry] for entry in occurrences]

    name, ext = os.path.splitext(os.path.basename(md_path))
    new_mdpath = os.path.join(md_dir(), f"{name}_dictation_zh{ext}")
    with get_file_object(new_mdpath, "w") as datafile:
        datafile.write(_add_zh_blanks(text, translations))
    ui_log("中文默写版 Markdown 已保存：%s", new_mdpath)

    # md_to_pdf 是同步阻塞调用，放进线程避免卡住事件循环
    with task_context("PDF 1/1"):
        pdfpath = await asyncio.to_thread(md_to_pdf, new_mdpath)
    _LOGGER.info("中文默写版完成：片段 %d 条（去重后 %d 条），耗时 %.2f 秒",
                 len(occurrences), unique_count, time.perf_counter() - started,
                 extra=timing_extra())
    return new_mdpath, pdfpath


async def dictation_zh_all() -> list[tuple[str, str]]:
    """为 output/md 下所有故事生成中文默写版 md 并转 PDF，返回成功的 (md, pdf) 列表。

        逐篇调用 dictation_zh；单篇失败只记录并跳过，不影响同批其他故事。

        Returns:
            成功生成的 (中文默写版 md 路径, pdf 路径) 列表；没有故事时返回空列表。
    """
    started = time.perf_counter()
    stories = find_story_mds()
    if not stories:
        ui_log("%s 下没有可生成中文默写版的故事，请先生成故事", md_dir(),
               level=logging.WARNING)
        return []
    total = len(stories)
    ui_log("开始为 %d 篇故事生成中文默写版……", total)
    results: list[tuple[str, str]] = []
    for index, md_path in enumerate(stories, 1):
        with task_context(f"中文默写 {index}/{total}"):
            try:
                results.append(await dictation_zh(md_path))
            except Exception as exc:
                ui_log("[%d/%d] 中文默写版生成失败，跳过：%s：%s",
                       index, total, md_path, exc,
                       level=logging.ERROR, exc_info=exc)
    _LOGGER.info("中文默写版批量完成：成功 %d/%d 篇，耗时 %.2f 秒",
                 len(results), total, time.perf_counter() - started,
                 extra=timing_extra())
    return results
