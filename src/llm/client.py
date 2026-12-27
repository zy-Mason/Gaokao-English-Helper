# Copyright (C) 2026 Mason 朱懿
"""模型客户端：进程级生效配置与 AsyncOpenAI 单例，负责发消息拿文本和图片转 base64。"""
import base64
import json
import logging
import os
import time
from typing import Any

from openai import AsyncOpenAI
from openai.types.chat import ChatCompletionMessage

__all__ = ["ask_ai_notool", "configure", "image_to_base64"]

# 与 infra/config.py 的初始值保持一致；入口加载配置后通过 configure 覆盖
_API_KEY = os.getenv("DEEPSEEK_API_KEY", "")
_BASE_URL = "https://api.deepseek.com/"
_MODEL = "deepseek-flash"
_client: AsyncOpenAI | None = None
_LOGGER = logging.getLogger(__name__)
# 与 infra/log.py 的模型分流标记一致（llm 不 import infra.log，保持零内部依赖）：
# 带该标记的记录只进入 model.log，不写入主日志与终端
_MODEL_CHANNEL = "model"


def configure(api_key: str, base_url: str, model: str) -> None:
    """应用生效配置；值变化时丢弃旧客户端，下次调用按新配置重建连接池。

        Args:
            api_key: 生效的 API Key。
            base_url: 模型服务的 base_url。
            model: 模型名称。

        Returns:
            无返回值；配置变化时重置客户端单例，下次请求按新配置重建连接池。
    """
    global _API_KEY, _BASE_URL, _MODEL, _client
    if (api_key, base_url, model) == (_API_KEY, _BASE_URL, _MODEL):
        return
    api_changed = api_key != _API_KEY
    _API_KEY, _BASE_URL, _MODEL = api_key, base_url, model
    _client = None
    _LOGGER.info("模型配置已更新：base_url=%s model=%s api_key=%s",
                 base_url, model, "已更新" if api_changed else "未变化")


def _get_client() -> AsyncOpenAI:
    """复用同一个客户端，避免每次请求都重建连接池。全局只有一个事件循环，客户端只建一次。

        Returns:
            进程级复用的 AsyncOpenAI 客户端实例，首次调用时按当前配置创建。
    """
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

        Args:
            messages: 对话消息列表，按普通 dict 构造。
            reasoning_effort: 推理强度，默认 high。
            response_format: 响应格式，默认 text，可传 json_object。

        Returns:
            模型返回的 ChatCompletionMessage，正文与推理内容分别取 content 与 reasoning_content。
    """
    client = _get_client()
    started = time.perf_counter()
    _log_model_input(messages)
    try:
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
    except Exception:
        _LOGGER.error(
            "模型请求失败：model=%s reasoning_effort=%s response_format=%s 耗时 %.2f 秒",
            _MODEL, reasoning_effort, response_format,
            time.perf_counter() - started, exc_info=True)
        raise
    elapsed = time.perf_counter() - started
    _log_usage(response, elapsed, reasoning_effort, response_format)
    return response.choices[0].message


def _format_messages(messages: list[dict[str, Any]]) -> str:
    """把模型输入消息转成可落盘文本：图片 data URL 用占位说明代替，其余内容完整保留。

        Args:
            messages: 模型输入的消息列表。

        Returns:
            格式化后的 JSON 文本；图片 data URL 被替换为长度占位，不写入 base64 原文。
    """
    sanitized: list[dict[str, Any]] = []
    for message in messages:
        content = message.get("content")
        if not isinstance(content, list):
            sanitized.append(message)
            continue
        parts: list[Any] = []
        for part in content:
            if isinstance(part, dict) and part.get("type") == "image_url":
                image = part.get("image_url")
                url = image.get("url", "") if isinstance(image, dict) else str(image)
                placeholder = f"<图片 data URL 已省略：{len(url)} 字符>"
                parts.append({**part, "image_url": {"url": placeholder}})
            else:
                parts.append(part)
        sanitized.append({**message, "content": parts})
    return json.dumps(sanitized, ensure_ascii=False, indent=2, default=str)


def _log_model_input(messages: list[dict[str, Any]]) -> None:
    """把模型输入完整写入模型日志通道（不截断，仅替换图片 base64）。

        Args:
            messages: 模型输入的消息列表。

        Returns:
            无返回值；以 DEBUG 级别写入 model.log 通道。
    """
    _LOGGER.debug("模型输入：%s", _format_messages(messages),
                  extra={"channel": _MODEL_CHANNEL})


def _log_usage(response: Any, elapsed: float, reasoning_effort: str,
               response_format: str) -> None:
    """记录单次模型调用的耗时与 token 用量（INFO 进主日志），并全量记录回答、推理与用量到模型日志。

        Args:
            response: 模型响应对象。
            elapsed: 本次调用耗时（秒）。
            reasoning_effort: 本次请求的推理强度。
            response_format: 本次请求的响应格式。

        Returns:
            无返回值；摘要以 INFO 输出，全文以 model 通道写入 model.log（不截断）。
    """
    usage = getattr(response, "usage", None)
    if usage is not None:
        hit = getattr(usage, "prompt_cache_hit_tokens", 0) or 0
        miss = getattr(usage, "prompt_cache_miss_tokens", 0) or 0
        total = getattr(usage, "total_tokens", 0) or 0
        completion = getattr(usage, "completion_tokens", 0) or 0
        details = getattr(usage, "completion_tokens_details", None)
        reasoning = getattr(details, "reasoning_tokens", 0) if details else 0
        reasoning = reasoning or 0
        safety = getattr(details, "safety_tokens", 0) if details else 0
        safety = safety or 0
        answer = max(completion - reasoning - safety, 0)  # 防止异常数据出现负数
        usage_format = (
            "model=%s effort=%s format=%s 耗时=%.2f秒 "
            "tokens(总=%s 缓存命中=%s 缓存未命中=%s 推理=%s 安全=%s 回答=%s completion=%s)")
        usage_args: tuple[object, ...] = (
            _MODEL, reasoning_effort, response_format, elapsed,
            total, hit, miss, reasoning, safety, answer, completion)
    else:
        usage_format = "model=%s effort=%s format=%s 耗时=%.2f秒（无 usage）"
        usage_args = (_MODEL, reasoning_effort, response_format, elapsed)
    _LOGGER.info("模型调用完成：" + usage_format, *usage_args)
    _LOGGER.debug("模型用量：" + usage_format, *usage_args,
                  extra={"channel": _MODEL_CHANNEL})
    choices = getattr(response, "choices", None) or []
    message = choices[0].message if choices else None
    content = getattr(message, "content", None) if message is not None else None
    reasoning_content = (getattr(message, "reasoning_content", None)
                         if message is not None else None)
    _LOGGER.debug("模型回答：%s", content if content else "（空）",
                  extra={"channel": _MODEL_CHANNEL})
    _LOGGER.debug("模型推理：%s", reasoning_content if reasoning_content else "（无）",
                  extra={"channel": _MODEL_CHANNEL})


def image_to_base64(image_path: str) -> str:
    """把图片读成 base64 字符串，供视觉模型以 data URL 传入。

        Args:
            image_path: 图片文件路径。

        Returns:
            图片文件内容的 base64 编码字符串。
    """
    with open(image_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode("utf-8")
