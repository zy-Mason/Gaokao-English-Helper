# Copyright (C) 2026 Mason 朱懿
"""结构化 JSON 调用的容错：结构或条数不合格时，把回答接回同一对话追问重发。

放在 flows 而不是 llm：llm 只负责「发消息拿文本」，什么算合格的 JSON 属于业务口径，
因此这里可以自由依赖 core.schema 与 llm.client，llm 自身则零内部依赖、位于最底层。
"""
from typing import Any, Callable, TypeVar

from ..core.schema import ITEMS_KEY, loads_object
from ..llm.client import ask_ai_notool

__all__ = ["ask_json_with_retry"]

# parse 回调的返回类型：打分是 list[int]，翻译是 dict[str, str]
_R = TypeVar("_R")


async def ask_json_with_retry(messages: list[dict[str, Any]], expected: int | None, what: str,
                              fields: str, max_attempts: int,
                              parse: Callable[[list[dict[str, Any]]], _R]) -> _R:
    """调用模型取 JSON，结构或条数不符时把回答接回对话要求重发。

    用于 flows/rank.py、flows/dictation.py（条数固定）与 flows/ocr.py（条数不定），
    三处只提供各自的 parse 回调。传输类故障不在此处理，由 SDK 重试后向上抛。

    :param messages: 完整的消息列表（system + user），纠正时会被原地追加
    :param expected: 期望的 items 条数；None 表示不校验条数（OCR 词条数由图片决定）
    :param what: 日志里的任务名，如“打分”“翻译”
    :param fields: 纠正提示里声明的字段，如“en、zh、score”
    :param max_attempts: 最大尝试次数（含首次）
    :param parse: 回调 parse(items) -> 业务结果，在结构校验后于 try 内执行；
                  抛 ValueError/KeyError/AttributeError 同样触发重发
    :return: parse 的业务结果
    """
    attempt = 1
    while True:
        answer = await ask_ai_notool(messages, reasoning_effort="low",
                                     response_format="json_object")
        content = answer.content or ""
        try:
            items = loads_object(content).get(ITEMS_KEY)
            if not isinstance(items, list):
                raise ValueError(f"返回里缺少 {ITEMS_KEY} 列表")
            if expected is not None and len(items) != expected:
                raise ValueError(
                    f"你返回了 {len(items)} 项，与输入的 {expected} 项不一致")
            return parse(items)
        except (ValueError, KeyError, AttributeError) as exc:
            reason = str(exc)
        if attempt >= max_attempts:
            raise ValueError(f"{what}共尝试 {attempt} 次仍不合格：{reason}")
        print(f"  {what}返回不合格（{reason}），接上对话重发第 {attempt + 1}/{max_attempts} 次")
        if content:
            messages.append({"role": "assistant", "content": content})
        if expected is None:
            ask = (f"{reason}。请输出一个 JSON 对象，其 {ITEMS_KEY} 为词条列表，"
                   f"每项只包含 {fields}，不要输出其它内容。")
        else:
            ask = (f"{reason}。请严格按输入顺序，原样输出全部 {expected} 项，"
                   f"每项只包含 {fields}，只输出一个 JSON 对象。")
        messages.append({"role": "user", "content": ask})
        attempt += 1
