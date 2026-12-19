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
from ..infra.log import task_context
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
    """把模型给的分数规范成 1-10 的整数。"""
    try:
        score = int(float(value))
    except (TypeError, ValueError):
        raise ValueError(f"无法解析的分数：{value!r}")
    return min(10, max(1, score))


async def _score_batch(batch: list[WordItem]) -> list[int]:
    """把一批词条交给模型打分，返回与 batch 等长、顺序一致的整数分数列表。

    JSON 解析、条数校验与不合格重发由 ask_json_with_retry 统一处理，
    这里只把通过校验的 items 里的 score 规范化，en 和 zh 保留原文。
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
    """
    list[WordItem]：返回与传入列表等长、顺序一致的新列表，每个元素是原词条的一份副本，但额外带上了 "score" 键。
    随机分组、重复 ROUNDS 轮打分后取平均，返回带一位小数 score 的新列表。
    每轮把所有词条重新随机打乱后按 BATCH_SIZE 切组，所有组并发请求（受
    MAX_CONCURRENCY 限制），各轮分数求平均；不改动传入的列表。
    打乱范围就是传入的整个列表：调用方（rank_library）传入的是全部图片词条的汇总，
    所以同一批里会混着不同图片的词条，不会局限于单个文件。
    传输故障由 SDK 重试（max_retries=2），内容不合格由 ask_json_with_retry
    在同一对话里追问（最多 MAX_ATTEMPTS 次）；仍失败的组跳过、该轮这些词条
    不计分，保留原分数（通常仍是 None），下次运行会补打。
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
        print(f"打分第 {round_index}/{ROUNDS} 轮：{len(order)} 个词条，共 {group_count} 组")
        _LOGGER.debug("打分第 %d/%d 轮：%d 个词条，共 %d 组",
                      round_index, ROUNDS, len(order), group_count)
        for group_index, start in enumerate(range(0, len(order), BATCH_SIZE), 1):
            groups.append((round_index, group_index, group_count,
                           order[start:start + BATCH_SIZE]))

    async def run(group: tuple[int, int, int, list[int]]) -> list[int]:
        round_index, group_index, group_count, indices = group
        with task_context(f"打分 第{round_index}轮 {group_index}/{group_count}组"):
            async with semaphore:
                print(f"  第 {round_index} 轮 {group_index}/{group_count} 组（{len(indices)} 个）……")
                _LOGGER.debug("开始请求打分：%d 个词条", len(indices))
                return await _score_batch([items[i] for i in indices])

    # 所有轮次、所有组一起入队，信号量控制实际并发数；单组最终失败不拖累其它组
    results = await asyncio.gather(
        *(run(group) for group in groups), return_exceptions=True)
    failed_groups = 0
    affected_items = 0
    for group, scores in zip(groups, results):
        if isinstance(scores, BaseException):
            print(f"  打分请求失败，跳过：第 {group[0]} 轮 {group[1]}/{group[2]} 组：{scores}")
            failed_groups += 1
            affected_items += len(group[3])
            with task_context(f"打分 第{group[0]}轮 {group[1]}/{group[2]}组"):
                _LOGGER.error("打分请求失败，跳过（%d 个词条）：%s",
                              len(group[3]), scores, exc_info=scores)
            continue
        for i, score in zip(group[3], scores):
            totals[i] += score
            counts[i] += 1
    _LOGGER.info("打分完成：成功 %d/%d 组，失败 %d 组，受影响词条 %d 个，耗时 %.2f 秒",
                 len(groups) - failed_groups, len(groups), failed_groups,
                 affected_items, time.perf_counter() - started)
    # 按实际成功轮数取平均；一轮都没成功的词条保留原值，避免把未打分覆盖成 0
    return cast(list[WordItem], [
        {**item, SCORE_KEY: round(total / count, 1) if count else item.get(SCORE_KEY)}
        for item, total, count in zip(items, totals, counts)])


async def rank_json(sourecjsonpath: str) -> list[WordItem]:
    """读取 sourecjsonpath 指定的单个词条文件，给未打分的词条打分并写回，返回全部词条。

    词条结构见 schema.WordItem，score 是多轮打分后保留一位小数的
    平均分；已带合法 score 的词条会跳过，所以重复运行不会重复请求模型。
    """
    started = time.perf_counter()
    items = load_items(sourecjsonpath)
    if not items:
        return []
    todolist = [i for i, item in enumerate(items) if not has_score(item)]
    # todolist 是一个下标列表，比如 [0, 3, 7]，表示第 0、3、7 个词条需要打分
    if todolist:
        print(f"待打分词条 {len(todolist)} 个，{len(items) - len(todolist)} 个已有分数跳过")
        _LOGGER.info("单文件待打分：%s（待打 %d 个，跳过 %d 个）", sourecjsonpath,
                     len(todolist), len(items) - len(todolist))
        ranked = await score_items([items[i] for i in todolist])
        for i, item in zip(todolist, ranked):
            items[i] = item
        save_items(items, sourecjsonpath)
        print(f"分数已写回：{sourecjsonpath}")
        _LOGGER.info("分数已写回：%s", sourecjsonpath)
    else:
        print("所有词条都已打过分，无需重复请求模型")
        _LOGGER.info("所有词条都已打过分，无需重复请求模型：%s", sourecjsonpath)
    _LOGGER.info("单文件打分完成：%s，词条 %d 条，耗时 %.2f 秒",
                 sourecjsonpath, len(items), time.perf_counter() - started)
    return items


async def rank_library() -> list[WordItem]:
    """给 data/json 下全部图片词条文件中未打分的词条打分并写回，返回汇总后的全部词条。

    运行时把每张图片的词条文件读成一个全局列表再挑未打分的词条，score_items
    在这个全局列表上每轮重新 shuffle，所以分组跨文件混合、不局限于单张图片。
    分数按来源写回各自的文件；已带合法分数的词条跳过，重复运行不会重复请求模型。
    """
    started = time.perf_counter()
    directory = json_dir()
    groups = load_library(directory)
    if not groups:
        print(f"{directory} 下没有词条文件，请先识别图片")
        _LOGGER.warning("%s 下没有词条文件，请先识别图片", directory)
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
        print(f"待打分词条 {len(todolist)} 个（来自 {len(groups)} 个文件），"
              f"{len(pool) - len(todolist)} 个已有分数跳过")
        _LOGGER.info("待打分词条 %d 个（来自 %d 个文件），%d 个已有分数跳过",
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
            print(f"分数已写回：{path}")
            _LOGGER.info("分数已写回：%s", path)
    else:
        print("所有词条都已打过分，无需重复请求模型")
        _LOGGER.info("所有词条都已打过分，无需重复请求模型")
    _LOGGER.info("词条库打分流程完成：文件 %d 个，词条 %d 条，耗时 %.2f 秒",
                 len(groups), len(pool), time.perf_counter() - started)
    return flatten_library(groups)
