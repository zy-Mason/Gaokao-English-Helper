# Copyright (C) 2026 Mason 朱懿
"""异步任务的通用重试：一批任务并发执行，失败项自动重试，成功项不再重复执行。"""
import asyncio
from collections.abc import Awaitable, Callable, Iterable
from typing import TypeVar

T = TypeVar("T")
R = TypeVar("R")


async def retry_failed(items: Iterable[T],
                       run: Callable[[T], Awaitable[R]],
                       max_attempts: int,
                       label: str = "任务",
                       describe: Callable[[T], str] | None = None) -> list[tuple[T, R]]:
    """并发处理 items，失败项最多重试 max_attempts 次，返回成功的 (item, result) 列表。

    run 是异步函数，接收一个 item，返回结果或抛异常；并发上限由 run 内部控制。
    每轮收集失败项后重试，成功的不再重复执行；仍失败的跳过，不影响其它项。

    :param items: 待处理项列表
    :param run: 异步处理函数，签名 run(item) -> result
    :param max_attempts: 最大尝试次数（含首次）
    :param label: 日志里的任务名，如“识别”“打分请求”
    :param describe: 可选，把 item 转成日志字符串的函数，默认 str
    :return: [(item, result), ...]，只含成功的项
    """
    pending = list(items)
    show: Callable[[T], str] = describe if describe is not None else str
    successes: list[tuple[T, R]] = []
    for attempt in range(1, max_attempts + 1):
        if not pending:
            break
        results = await asyncio.gather(
            *(run(item) for item in pending), return_exceptions=True)
        failed: list[T] = []
        for item, result in zip(pending, results):
            if isinstance(result, BaseException):
                print(f"  {label}失败（第 {attempt}/{max_attempts} 次）："
                      f"{show(item)}：{result}")
                failed.append(item)
            else:
                successes.append((item, result))
        pending = failed
    for item in pending:
        print(f"  {label}多次重试仍失败，跳过：{show(item)}")
    return successes
