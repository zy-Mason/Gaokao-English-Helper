# Copyright (C) 2026 Mason 朱懿
from typing import Any

from .prompt import jsoner
from .ai import ask_ai_notool


async def aijsoner(text: str) -> str:
    """返回一个字符串，为 {"items": [{"en", "zh"}, ...]} 的 JSON；结构定义见 tools/schema.py"""
    messages: list[dict[str, Any]] = [
        {"role": "system", "content": jsoner}, {"role": "user", "content": text}]
    answer = await ask_ai_notool(messages, response_format="json_object", reasoning_effort="low")
    return answer.content or ""
