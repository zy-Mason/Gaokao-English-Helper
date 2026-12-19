# Copyright (C) 2026 Mason 朱懿
"""结构化 JSON 调用的容错：结构、条数或词条对应不合格时，把回答接回同一对话追问重发。

放在 flows 而不是 llm：llm 只负责「发消息拿文本」，什么算合格的 JSON 属于业务口径，
因此这里可以自由依赖 core.schema 与 llm.client，llm 自身则零内部依赖、位于最底层。
"""
import logging
from typing import Any, Callable, TypeVar

from ..core.schema import EN_KEY, ITEMS_KEY, loads_object
from ..llm.client import ask_ai_notool

__all__ = ["ask_json_with_retry"]

_LOGGER = logging.getLogger(__name__)

# parse 回调的返回类型：打分是 list[int]，翻译是 dict[str, str]
_R = TypeVar("_R")


def _ensure_same_en(expected_en: list[str], items: list[dict[str, Any]]) -> None:
    """校验模型按输入顺序原样返回 en；改写或重排会让分数/译文静默配错词条。"""
    if len(items) != len(expected_en):
        raise ValueError(
            f"你返回了 {len(items)} 项，与输入的 {len(expected_en)} 项不一致")
    for index, (want, item) in enumerate(zip(expected_en, items), 1):
        got = str(item.get(EN_KEY) or "").strip()
        # 只比较去除首尾空白后的原文，大小写差异不影响按位置对应
        if got.casefold() != want.strip().casefold():
            raise ValueError(
                f"第 {index} 项 en 与输入不一致：应为 {want!r}，实际为 {got!r}")


async def ask_json_with_retry(messages: list[dict[str, Any]], expected: int | None, what: str,
                              fields: str, max_attempts: int,
                              parse: Callable[[list[dict[str, Any]]], _R],
                              expected_en: list[str] | None = None,
                              reasoning_effort: str = "low") -> _R:
    """调用模型取 JSON，结构、条数或词条对应不符时把回答接回对话要求重发。

    用于 flows/rank.py、flows/dictation.py（条数固定）与 flows/ocr.py、
    flows/writing_picker.py（条数不定/允许丢弃子集），各调用方只提供各自的 parse 回调。
    传输类故障不在此处理，由 SDK 重试后向上抛。

    :param messages: 完整的消息列表（system + user），纠正时会被原地追加
    :param expected: 期望的 items 条数；None 表示不校验条数（OCR 词条数由图片决定，
                     写作打标签允许模型只返回有用词条的子集）
    :param what: 日志里的任务名，如“打分”“翻译”
    :param fields: 纠正提示里声明的字段，如“en、zh、score”
    :param max_attempts: 最大尝试次数（含首次）
    :param parse: 回调 parse(items) -> 业务结果，在结构校验后于 try 内执行；
                  抛 ValueError/KeyError/AttributeError 同样触发重发
    :param expected_en: 输入各项的 en（按顺序）；提供时校验模型返回的 en 与之一一对应，
                        防止改写或重排后按位置把分数、译文配错
    :param reasoning_effort: 透传给模型的推理强度（默认 low，写作打标签用 max）
    :return: parse 的业务结果
    """
    attempt = 1
    while True:
        answer = await ask_ai_notool(messages, reasoning_effort=reasoning_effort,
                                     response_format="json_object")
        content = answer.content or ""
        try:
            items = loads_object(content).get(ITEMS_KEY)
            if not isinstance(items, list):
                raise ValueError(f"返回里缺少 {ITEMS_KEY} 列表")
            if expected is not None and len(items) != expected:
                raise ValueError(
                    f"你返回了 {len(items)} 项，与输入的 {expected} 项不一致")
            if expected_en is not None:
                _ensure_same_en(expected_en, items)
            result = parse(items)
            if attempt > 1:
                _LOGGER.info("%s在第 %d 次尝试后返回合格结果", what, attempt)
            return result
        except (ValueError, KeyError, AttributeError) as exc:
            reason = str(exc)
            _LOGGER.warning("%s返回不合格（第 %d/%d 次）：%s", what, attempt,
                            max_attempts, reason)
            if content:
                _LOGGER.debug("%s不合格回答摘要（第 %d 次）：%s", what, attempt,
                              content[:200].replace("\n", " "))
        if attempt >= max_attempts:
            _LOGGER.error("%s共尝试 %d 次仍不合格：%s", what, attempt, reason)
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
