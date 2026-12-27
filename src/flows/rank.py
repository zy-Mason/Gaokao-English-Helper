# Copyright (C) 2026 Mason 朱懿
"""词条打分：汇总全部图片词条文件后全局随机分组，每批打 1–10 分，多轮取平均并写回各自文件。"""
import asyncio
import json
import logging
import random
import time
from typing import Any, cast

from ..core.schema import EN_KEY, SCORE_KEY, ZH_KEY, WordItem, has_score
from ..core.store import flatten_library, load_items, load_library, save_items
from ..infra.log import elapsed, task_context, timing_extra, ui_log
from ..infra.paths import json_dir
from ..llm.prompts import get_prompt

from .json_retry import ask_json_with_retry

__all__ = [
    "BATCH_SIZE", "MAX_ATTEMPTS", "MAX_CONCURRENCY", "ROUNDS",
    "rank_json", "rank_library", "score_items",
]

_LOGGER = logging.getLogger(__name__)

# 每组词条数，一次问太多模型容易迷失
BATCH_SIZE = 25
# 重复打分轮数，每轮重新随机分组，最后取各轮平均分
ROUNDS = 3
# 同时进行的打分请求数，太高容易触发接口限流
MAX_CONCURRENCY = 50
# 模型返回不合格时同一对话内追问的最大尝试次数（含首次）
MAX_ATTEMPTS = 3


def _parse_score(value: Any) -> int:
    """把模型给的分数规范成 1-10 的整数。

        Args:
            value: 模型返回的原始分数。

        Returns:
            规范到 1–10 范围内的整数；无法解析时抛 ValueError。
    """
    try:
        score = int(float(value))
    except (TypeError, ValueError):
        raise ValueError(f"无法解析的分数：{value!r}")
    return min(10, max(1, score))


async def _score_batch(batch: list[WordItem]) -> list[int]:
    """把一批词条交给模型打分，返回与 batch 等长、顺序一致的整数分数列表。

        JSON 解析、条数校验与不合格重发由 ask_json_with_retry 统一处理，
        这里只把通过校验的 items 里的 score 规范化，en 和 zh 保留原文。

        Args:
            batch: 一批待打分词条。

        Returns:
            与 batch 等长、顺序一致的 1–10 整数分数列表。
    """
    payload: list[dict[str, str]] = [
        {EN_KEY: item[EN_KEY], ZH_KEY: item[ZH_KEY]} for item in batch]
    messages: list[dict[str, Any]] = [
        {"role": "system", "content": get_prompt("ranker")},
        {"role": "user", "content": json.dumps(payload, ensure_ascii=False)},
    ]
    return await ask_json_with_retry(
        messages, len(batch), "打分", "en、zh、score", MAX_ATTEMPTS,
        parse=lambda items: [_parse_score(res.get(SCORE_KEY)) for res in items],
        expected_en=[item[EN_KEY] for item in batch])


async def score_items(items: list[WordItem]) -> list[WordItem]:
    """给传入词条随机分组、重复 ROUNDS 轮打分后取平均，返回带一位小数 score 的新列表。

        每轮把所有词条重新随机打乱后按 BATCH_SIZE 切组，所有组并发请求（受
        MAX_CONCURRENCY 限制），各轮分数求平均；不改动传入的列表。

        Args:
            items: 待打分词条列表，调用方传入的列表不会被修改。

        Returns:
            与输入等长、顺序一致的新词条列表，每项带一位小数 score；
            一轮都没成功的词条保留原分数。
    """
    if not items:
        return []
    started = time.perf_counter()
    _LOGGER.info("打分开始：词条 %d 个，%d 轮，每组 %d，并发上限 %d",
                 len(items), ROUNDS, BATCH_SIZE, MAX_CONCURRENCY)
    totals: list[int] = [0] * len(items)
    counts: list[int] = [0] * len(items)
    semaphore = asyncio.Semaphore(MAX_CONCURRENCY)
    groups: list[tuple[int, int, int, list[int]]] = []
    for round_index in range(1, ROUNDS + 1):
        order = list(range(len(items)))
        random.shuffle(order)
        group_count = (len(order) + BATCH_SIZE - 1) // BATCH_SIZE
        ui_log("打分第 %d/%d 轮：%d 个词条，共 %d 组",
               round_index, ROUNDS, len(order), group_count)
        for group_index, start in enumerate(range(0, len(order), BATCH_SIZE), 1):
            groups.append((round_index, group_index, group_count,
                           order[start:start + BATCH_SIZE]))

    async def run(group: tuple[int, int, int, list[int]]) -> list[int]:
        """并发执行一轮中的一个打分分组。

            Args:
                group: (轮次, 组内序号, 组总数, 词条下标列表) 元组。

            Returns:
                与该组下标顺序一致的整数分数列表。
        """
        round_index, group_index, group_count, indices = group
        with task_context(f"打分 第{round_index}轮 {group_index}/{group_count}组"):
            async with semaphore:
                ui_log("  第 %d 轮 %d/%d 组（%d 个）……",
                       round_index, group_index, group_count, len(indices))
                with elapsed(f"打分分组 第{round_index}轮 {group_index}/{group_count}组"):
                    return await _score_batch([items[i] for i in indices])

    # 所有轮次、所有组一起入队，信号量控制实际并发数；单组最终失败不拖累其它组
    results = await asyncio.gather(
        *(run(group) for group in groups), return_exceptions=True)
    failed_groups = 0
    affected_items = 0
    for group, scores in zip(groups, results):
        if isinstance(scores, BaseException):
            with task_context(f"打分 第{group[0]}轮 {group[1]}/{group[2]}组"):
                ui_log("  打分请求失败，跳过：第 %d 轮 %d/%d 组：%s",
                       group[0], group[1], group[2], scores,
                       level=logging.ERROR, exc_info=scores)
            failed_groups += 1
            affected_items += len(group[3])
            continue
        for i, score in zip(group[3], scores):
            totals[i] += score
            counts[i] += 1
    _LOGGER.info("打分完成：成功 %d/%d 组，失败 %d 组，受影响词条 %d 个，耗时 %.2f 秒",
                 len(groups) - failed_groups, len(groups), failed_groups,
                 affected_items, time.perf_counter() - started,
                 extra=timing_extra())
    # 按实际成功轮数取平均；一轮都没成功的词条保留原值，避免把未打分覆盖成 0
    return cast(list[WordItem], [
        {**item, SCORE_KEY: round(total / count, 1) if count else item.get(SCORE_KEY)}
        for item, total, count in zip(items, totals, counts)])


async def rank_json(sourecjsonpath: str) -> list[WordItem]:
    """读取 sourecjsonpath 指定的单个词条文件，给未打分的词条打分并写回，返回全部词条。

        词条结构见 schema.WordItem，score 是多轮打分后保留一位小数的
        平均分；已带合法 score 的词条会跳过，所以重复运行不会重复请求模型。

        Args:
            sourecjsonpath: 单个词条库 JSON 文件路径。

        Returns:
            写回后的全部词条列表；文件为空时返回空列表。
    """
    started = time.perf_counter()
    items = load_items(sourecjsonpath)
    if not items:
        return []
    todolist = [i for i, item in enumerate(items) if not has_score(item)]
    # todolist 是一个下标列表，比如 [0, 3, 7]，表示第 0、3、7 个词条需要打分
    if todolist:
        ui_log("待打分词条 %d 个，%d 个已有分数跳过：%s",
               len(todolist), len(items) - len(todolist), sourecjsonpath)
        ranked = await score_items([items[i] for i in todolist])
        for i, item in zip(todolist, ranked):
            items[i] = item
        save_items(items, sourecjsonpath)
        ui_log("分数已写回：%s", sourecjsonpath)
    else:
        ui_log("所有词条都已打过分，无需重复请求模型")
    _LOGGER.info("单文件打分完成：%s，词条 %d 条，耗时 %.2f 秒",
                 sourecjsonpath, len(items), time.perf_counter() - started,
                 extra=timing_extra())
    return items


async def rank_library() -> list[WordItem]:
    """给 data/json 下全部图片词条文件中未打分的词条打分并写回，返回汇总后的全部词条。

        分数按来源写回各自的文件；已带合法分数的词条跳过，重复运行不会重复请求模型。

        Returns:
            汇总后的全部词条列表；词条库为空时返回空列表。
    """
    started = time.perf_counter()
    directory = json_dir()
    groups = load_library(directory)
    if not groups:
        ui_log("%s 下没有词条文件，请先识别图片", directory, level=logging.WARNING)
        return []
    # pool 是汇总后的全局词条列表；refs 记录每条来自 (第几个文件, 文件内下标)，用于写回
    pool: list[WordItem] = []
    refs: list[tuple[int, int]] = []
    for file_index, (_, items) in enumerate(groups):
        for item_index, item in enumerate(items):
            pool.append(item)
            refs.append((file_index, item_index))
    if not pool:
        _LOGGER.warning("词条库为空：%s", directory)
        return []
    todolist = [i for i, item in enumerate(pool) if not has_score(item)]
    # todolist 是汇总列表里的下标，比如 [0, 3, 7]，表示第 0、3、7 个词条需要打分
    if todolist:
        ui_log("待打分词条 %d 个（来自 %d 个文件），%d 个已有分数跳过",
               len(todolist), len(groups), len(pool) - len(todolist))
        ranked = await score_items([pool[i] for i in todolist])
        dirty: set[int] = set()
        for i, item in zip(todolist, ranked):
            file_index, item_index = refs[i]
            groups[file_index][1][item_index] = item
            dirty.add(file_index)
        for file_index in sorted(dirty):
            path, items = groups[file_index]
            save_items(items, path)
            ui_log("分数已写回：%s", path)
    else:
        ui_log("所有词条都已打过分，无需重复请求模型")
    _LOGGER.info("词条库打分流程完成：文件 %d 个，词条 %d 条，耗时 %.2f 秒",
                 len(groups), len(pool), time.perf_counter() - started,
                 extra=timing_extra())
    return flatten_library(groups)
