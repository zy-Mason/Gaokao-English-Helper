# Copyright (C) 2026 Mason 朱懿
"""批量生成英语小故事：选词 → 调模型写作并生成词汇清单 → 落盘 md/json → 转 PDF。"""
import asyncio
import json
import logging
import os
import random
import time
from datetime import datetime
from typing import Any

from ..core.render import append_story_vocab_section, render
from ..core.schema import EN_KEY, ITEMS_KEY, STORY_KEY, ZH_KEY, WordItem
from ..core.select import select_items
from ..infra.io import get_file_object, unique_path
from ..infra.log import elapsed, task_context, timing_extra, ui_log
from ..infra.paths import md_dir, story_json_path
from ..infra.pdf import md_to_pdf
from ..llm.client import ask_ai_notool
from ..llm.prompts import (STORY_NAME_SAMPLE, STORY_VOCAB_PROMPT,
                           build_story_messages, get_story_names)

from .dictation import BOLD_PATTERN, MAX_ATTEMPTS
from .json_retry import ask_json_with_retry
from .rank import rank_library

__all__ = ["STORY_CONCURRENCY", "draft_story", "make_stories", "story_to_pdf"]

_LOGGER = logging.getLogger(__name__)

# 同时生成的故事数上限，太高容易触发接口限流；篇数超过它时 CLI / Web 入口会要求二次确认
STORY_CONCURRENCY = 5


def _collect_vocab_problems(items: list[Any], bold_words: list[str]) -> list[str]:
    """一次收集词汇清单与正文加粗的全部出入，供模型在同一轮里全部改对。

        Args:
            items: 模型返回的词汇清单条目。
            bold_words: 故事正文中按出现顺序提取的加粗英文列表。

        Returns:
            描述所有出入的中文问题列表；完全一致时返回空列表。
    """
    problems: list[str] = []
    total = len(bold_words)
    if len(items) != total:
        problems.append(
            f"你返回了 {len(items)} 项，与故事正文的 {total} 处加粗不一致，"
            "请按加粗出现顺序逐处列出全部条数")
    for index, item in enumerate(items, 1):
        if index > total:
            problems.append(f"第 {index} 项是多余的，应删除")
            continue
        if not isinstance(item, dict):
            problems.append(f"第 {index} 项不是对象，应为包含 en 与 zh 的对象")
            continue
        want = bold_words[index - 1].strip()
        en = str(item.get(EN_KEY) or "").strip()
        zh = str(item.get(ZH_KEY) or "").strip()
        if not en:
            problems.append(f"第 {index} 项缺少英文，应为 {want!r}")
        elif en.casefold() != want.casefold():
            problems.append(f"第 {index} 项英文与正文加粗不一致：应为 {want!r}，实际为 {en!r}")
        if not zh:
            problems.append(f"第 {index} 项缺少中文译文")
    if len(items) < total:
        missing = "、".join(
            f"第 {index} 项 {word.strip()!r}"
            for index, word in enumerate(bold_words[len(items):], len(items) + 1))
        problems.append(f"还缺少：{missing}")
    return problems


def _parse_vocab(items: list[Any], bold_words: list[str]) -> list[dict[str, str]]:
    """校验词汇清单，全部问题一次汇总抛出；合格时返回只保留 en 与 zh 的列表。

        Args:
            items: 模型返回的词汇清单条目。
            bold_words: 故事正文中按出现顺序提取的加粗英文列表。

        Returns:
            只保留 en 与 zh 的词汇清单；存在出入时抛 ValueError。
    """
    problems = _collect_vocab_problems(items, bold_words)
    if problems:
        raise ValueError("；".join(problems))
    return [{EN_KEY: str(item.get(EN_KEY) or "").strip(),
             ZH_KEY: str(item.get(ZH_KEY) or "").strip()} for item in items]


async def _request_vocab(messages: list[dict[str, Any]], story: str,
                         bold_words: list[str]) -> list[dict[str, str]]:
    """在同一对话里追问词汇清单 JSON，返回逐次加粗校验通过的 en/zh 列表。

        Args:
            messages: 与模型写故事时共用的对话消息列表，会被原地追加。
            story: 已生成的故事正文。
            bold_words: 故事正文中按出现顺序提取的加粗英文列表。

        Returns:
            逐处加粗校验通过的 en/zh 词汇清单列表。
    """
    messages.append({"role": "assistant", "content": story})
    messages.append({"role": "user", "content": STORY_VOCAB_PROMPT})

    def parse(items: list[Any]) -> list[dict[str, str]]:
        """把模型返回的词汇清单条目解析成只保留 en 与 zh 的列表。

            Args:
                items: 模型返回的词汇清单条目。

            Returns:
                只保留 en 与 zh 的词汇清单。
        """
        return _parse_vocab(items, bold_words)

    return await ask_json_with_retry(
        messages, None, "词汇清单", "en、zh", MAX_ATTEMPTS, parse=parse)


async def draft_story(top_items: list[WordItem], tag: str = "") -> str:
    """把选好的词条交给模型写成故事并整理词汇清单，落盘 md/json，返回 md 路径。

        Args:
            top_items: 已按分数排好序并截取的词条列表。
            tag: 文件名后缀，并发生成多个故事时用序号区分，如 "_1"、"_2"。

        Returns:
            生成的 md 文件路径，末尾附词汇清单表格；同主名 json 存放纯故事原文与逐处词汇清单。
    """
    started = time.perf_counter()
    _LOGGER.debug("开始写故事：词条 %d 个，tag=%s", len(top_items), tag or "-")
    # 渲染成扁平文本，交给模型写故事
    text = render({ITEMS_KEY: top_items})
    # 每次只随机抽 STORY_NAME_SAMPLE 个人名喂给模型，不把整份名单塞进去
    pool = get_story_names()
    names = random.sample(pool, min(STORY_NAME_SAMPLE, len(pool)))
    _LOGGER.debug("本次故事随机人名：%s", "、".join(names))
    messages = build_story_messages(names, text)
    ui_log("正在让模型写故事……")
    with elapsed(f"写故事：{tag or '单篇'}"):
        answer = await ask_ai_notool(messages, reasoning_effort="max")
    story = answer.content or ""
    # 文件名带时间戳和序号；同名时由 unique_path 追加序号，不覆盖旧故事
    mdpath = unique_path(
        os.path.join(md_dir(), f"story_{datetime.now():%Y%m%d_%H%M%S}{tag}.md"))
    with get_file_object(mdpath, "w") as datafile:
        datafile.write(story)
    ui_log("Markdown 已保存：%s（耗时 %.2f 秒）", mdpath,
           time.perf_counter() - started)

    # 故事先落盘，再在同一对话里追问逐处加粗的词汇清单；清单不合格只影响该篇，不删已保存的故事
    bold_words = BOLD_PATTERN.findall(story)
    storypath = story_json_path(mdpath)
    if bold_words:
        ui_log("共 %d 处加粗，正在让模型输出词汇清单……", len(bold_words))
        with elapsed(f"词汇清单：{tag or '单篇'}"):
            vocab_items = await _request_vocab(messages, story, bold_words)
        with get_file_object(storypath, "w") as datafile:
            json.dump({STORY_KEY: story, ITEMS_KEY: vocab_items}, datafile,
                      ensure_ascii=False, indent=4)
        # 词汇表紧跟故事正文，版式与写作表达整理一致；表格不使用加粗，不影响默写扫描
        with get_file_object(mdpath, "w") as datafile:
            datafile.write(append_story_vocab_section(story, vocab_items))
        ui_log("故事数据已保存：%s（原文与 %d 条词汇清单）", storypath, len(vocab_items))
        ui_log("词汇表已追加到故事末尾：%s", mdpath)
    else:
        _LOGGER.warning("故事里没有加粗词汇，跳过词汇清单请求：%s", mdpath)
        with get_file_object(storypath, "w") as datafile:
            json.dump({STORY_KEY: story, ITEMS_KEY: []}, datafile,
                      ensure_ascii=False, indent=4)
    return mdpath


async def make_stories(word_num: int, pool_num: int | None = None,
                       count: int = 1) -> list[str]:
    """并发生成 count 个故事，返回成功落盘的 md 路径列表。

        每个故事单独选词；词条来自 data/json 下全部素材的词条文件，运行时汇总成
        一份全局列表再选词（选词跨文件，不受单份素材限制）；还没有分数时会顺带补打分。

        Args:
            word_num: 每篇要用的词条数。
            pool_num: 概率抽样的候选池大小；None 时直接取分数最高的 word_num 个。
            count: 要并发生成的故事数量。

        Returns:
            成功落盘的 md 路径列表；词条库为空时返回空列表。
    """
    items = await rank_library()
    if not items:
        ui_log("词条库里没有可用的词条，请先识别图片再生成故事", level=logging.WARNING)
        return []
    count = max(1, count)
    started = time.perf_counter()
    _LOGGER.info("开始生成故事：%d 篇，每篇取 %d 个词条，词条库 %d 条",
                 count, word_num, len(items))
    # 信号量控制实际并发数，避免一次发出过多写故事请求
    semaphore = asyncio.Semaphore(STORY_CONCURRENCY)

    async def run(index: int) -> str:
        """选词并生成单个故事，写故事前按序号打任务上下文。

            Args:
                index: 故事在本次批次中的序号（从 1 开始）。

            Returns:
                生成的故事 md 路径。
        """
        with task_context(f"故事 {index}/{count}"):
            top_items = select_items(items, word_num, pool_num)
            if pool_num is None:
                how = f"取分数最高的 {len(top_items)} 个"
            else:
                how = (f"从分数最高的 {min(pool_num, len(items))} 个里"
                       f"按分数概率抽 {len(top_items)} 个")
            chosen = "、".join(str(item.get(EN_KEY, "")) for item in top_items[:20])
            _LOGGER.debug("选词完成：%d 个（%s%s）", len(top_items), chosen,
                          "…" if len(top_items) > 20 else "")
            ui_log("[%d/%d] 共 %d 个词条，%s生成故事",
                   index, count, len(items), how)
            async with semaphore:
                # 多篇时用序号做文件名后缀，避免并发生成写同一个文件
                tag = "" if count == 1 else f"_{index}"
                return await draft_story(top_items, tag)

    results = await asyncio.gather(*(run(index) for index in range(1, count + 1)),
                                   return_exceptions=True)
    mdpaths: list[str] = []
    failed = 0
    for index, result in enumerate(results, 1):
        if isinstance(result, BaseException):
            failed += 1
            with task_context(f"故事 {index}/{count}"):
                ui_log("[%d/%d] 故事生成失败：%s", index, count, result,
                       level=logging.ERROR, exc_info=result)
        else:
            mdpaths.append(result)
    _LOGGER.info("故事生成完成：成功 %d/%d 篇，失败 %d 篇，耗时 %.2f 秒",
                 len(mdpaths), count, failed, time.perf_counter() - started,
                 extra=timing_extra())
    return mdpaths


async def story_to_pdf(word_num: int, pool_num: int | None = None,
                       count: int = 1) -> None:
    """并发生成 count 个故事并转 PDF；一篇都没生成时直接返回。

        Args:
            word_num: 每篇要用的词条数。
            pool_num: 指定时按分数分配概率，从分数最高的 pool_num 个词条中抽取。
            count: 要并发生成的故事数量。

        Returns:
            无返回值；任一 PDF 转换失败时抛出该异常。
    """
    mdpaths = await make_stories(word_num, pool_num, count)
    if not mdpaths:
        _LOGGER.warning("没有生成任何故事，跳过 PDF 转换")
        return
    started = time.perf_counter()
    total_pdf = len(mdpaths)
    _LOGGER.info("开始转换故事 PDF：%d 篇", total_pdf)

    async def convert(index: int, path: str) -> str:
        """把单个故事 md 转换成 PDF。

            Args:
                index: PDF 在批次中的序号（从 1 开始）。
                path: 故事 md 文件路径。

            Returns:
                生成的 pdf 文件路径。
        """
        with task_context(f"PDF {index}/{total_pdf}"):
            return await asyncio.to_thread(md_to_pdf, path)

    # md_to_pdf 是同步阻塞调用，放进线程并并发转换多个 PDF
    results = await asyncio.gather(
        *(convert(index, path) for index, path in enumerate(mdpaths, 1)),
        return_exceptions=True)
    pdfpaths: list[str] = []
    first_error: BaseException | None = None
    for index, (path, result) in enumerate(zip(mdpaths, results), 1):
        if isinstance(result, BaseException):
            with task_context(f"PDF {index}/{total_pdf}"):
                _LOGGER.error("故事转 PDF 失败（第 %d/%d 篇：%s）：%s",
                              index, total_pdf, path, result,
                              exc_info=result)
            if first_error is None:
                first_error = result
        else:
            pdfpaths.append(result)
    if first_error is not None:
        raise first_error
    _LOGGER.info("故事 PDF 转换完成：%d 篇，耗时 %.2f 秒", len(pdfpaths),
                 time.perf_counter() - started, extra=timing_extra())
