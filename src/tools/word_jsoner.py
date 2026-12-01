# Copyright (C) 2026 Mason 朱懿
from typing import Any

from llm.client import ask_ai_notool
from llm.prompts import jsoner


async def aijsoner(text: str) -> str:
    """返回一个字符串，为 {"items": [{"en", "zh"}, ...]} 的 JSON；结构定义见 core/schema.py"""
    messages: list[dict[str, Any]] = [
        {"role": "system", "content": jsoner}, {"role": "user", "content": text}]
    answer = await ask_ai_notool(messages, response_format="json_object", reasoning_effort="low")
    return answer.content or ""
