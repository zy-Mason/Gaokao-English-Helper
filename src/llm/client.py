# Copyright (C) 2026 Mason 朱懿
"""模型客户端：进程级生效配置与 AsyncOpenAI 单例，负责发消息拿文本和图片转 base64。"""
import base64
import os
from typing import Any

from openai import AsyncOpenAI
from openai.types.chat import ChatCompletionMessage

__all__ = ["ask_ai_notool", "configure", "image_to_base64"]

# 与 infra/config.py 的初始值保持一致；入口加载配置后通过 configure 覆盖
_API_KEY = os.getenv("DEEPSEEK_API_KEY", "")
_BASE_URL = "https://api.deepseek.com/"
_MODEL = "deepseek-flash"
_client: AsyncOpenAI | None = None


def configure(api_key: str, base_url: str, model: str) -> None:
    """应用生效配置；值变化时丢弃旧客户端，下次调用按新配置重建连接池。"""
    global _API_KEY, _BASE_URL, _MODEL, _client
    if (api_key, base_url, model) == (_API_KEY, _BASE_URL, _MODEL):
        return
    _API_KEY, _BASE_URL, _MODEL = api_key, base_url, model
    _client = None


def _get_client() -> AsyncOpenAI:
    """复用同一个客户端，避免每次请求都重建连接池。全局只有一个事件循环，客户端只建一次。"""
    global _client
    if _client is None:
        # 传输类故障（断连、超时、408/409/429/5xx）由 SDK 退避重试 2 次（共 3 次尝试）
        _client = AsyncOpenAI(
            api_key=_API_KEY,
            base_url=_BASE_URL,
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
    允许 DeepSeek 侧的取值（如 "max"），故这几处按第三方实现放宽检查。
    """
    client = _get_client()
    # 装了 openai 时整调用会因参数与 SDK 联合类型不完全对齐而落到 call-overload；
    # 没装时这一行 ignore 用不到，mypy.ini 已关掉 warn_unused_ignores 以兼容两种环境
    response = await client.chat.completions.create(  # type: ignore[call-overload]
        model=_MODEL,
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


def image_to_base64(image_path: str) -> str:
    """把图片读成 base64 字符串，供视觉模型以 data URL 传入。"""
    with open(image_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode("utf-8")
