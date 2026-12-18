# Copyright (C) 2026 Mason 朱懿
import base64
import os
from typing import Any, Callable, TypeVar

from openai import AsyncOpenAI
from openai.types.chat import ChatCompletionMessage

from ..core.schema import ITEMS_KEY, loads_object

# parse 回调的返回类型：打分是 list[int]，翻译是 dict[str, str]
R = TypeVar("R")

_client: AsyncOpenAI | None = None


def _get_client() -> AsyncOpenAI:
    """复用同一个客户端，避免每次请求都重建连接池。全局只有一个事件循环，客户端只建一次。"""
    global _client
    if _client is None:
        # 传输类故障（断连、超时、408/409/429/5xx）由 SDK 退避重试 2 次（共 3 次尝试）
        _client = AsyncOpenAI(
            api_key=os.getenv('DEEPSEEK_API_KEY'),
            base_url="https://api.deepseek.com/",
            max_retries=2,
        )
    # noinspection bad-return
    return _client


# noinspection bad-argument-type
async def ask_ai_notool(messages: list[dict[str, Any]],
                        reasoning_effort: str = "high",
                        response_format: str = "text") -> ChatCompletionMessage:
    """返回一个message,使用.content,.reasoning_content获得内容。记得在协程里面await

    messages 按普通 dict 构造，与 openai 的联合类型不完全对齐；reasoning_effort
    允许 DeepSeek 侧的取值（如 "max"），故这两处按第三方实现放宽检查。
    """
    client = _get_client()
    response = await client.chat.completions.create(
        model="deepseek-flash",
        messages=messages,  # type: ignore[arg-type]
        stream=False,
        reasoning_effort=reasoning_effort,  # type: ignore[arg-type]
        extra_body={"thinking": {"type": "enabled"}},
        response_format={"type": response_format},  # type: ignore[arg-type]
        max_tokens=100000,
        tool_choice="none",)

    if os.environ.get("DEBUG") == "true":
        usage = response.usage

        hit = getattr(usage, "prompt_cache_hit_tokens", 0) or 0
        miss = getattr(usage, "prompt_cache_miss_tokens", 0) or 0
        total = getattr(usage, "total_tokens", 0) or 0

        completion = getattr(usage, "completion_tokens", 0) or 0

        details = getattr(usage, "completion_tokens_details", None)
        reasoning = getattr(details, "reasoning_tokens", 0) if details else 0
        reasoning = reasoning or 0

        safety = getattr(details, "safety_tokens", 0) if details else 0
        safety = safety or 0

        answer = completion - reasoning - safety
        answer = max(answer, 0)  # 防止异常数据出现负数

        print(f"缓存命中：{hit} tokens")
        print(f"缓存未命中：{miss} tokens")
        print(f"总：{total} tokens")
        print(f"推理：{reasoning} tokens")
        print(f"安全审核：{safety} tokens")
        print(f"正式回答：{answer} tokens")
        print(f"completion 总输出：{completion} tokens")
        print(f"回答：{usage.completion_tokens} tokens")
        reason = response.choices[0].message.reasoning_content
        print(f"推理内容：{reason}")
    return response.choices[0].message


async def ask_json_with_retry(messages: list[dict[str, Any]], expected: int | None, what: str,
                              fields: str, max_attempts: int,
                              parse: Callable[[list[dict[str, Any]]], R]) -> R:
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


def image_to_base64(image_path: str) -> str:
    """把图片读成 base64 字符串，供视觉模型以 data URL 传入。"""
    with open(image_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode("utf-8")




