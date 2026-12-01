# Copyright (C) 2026 Mason 朱懿
"""手动调试：验证模型连通性与 ask_ai_notool 的基本调用。

需要环境变量 DEEPSEEK_API_KEY。运行：python src/test/ai.py
"""
import asyncio
import sys
from pathlib import Path

# 允许直接运行本文件：把 src 加入 sys.path，才能 import llm / flows / core
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from llm.client import ask_ai_notool  # noqa: E402


async def _main() -> None:
    messages = [{"role": "user", "content": "Hello, how are you?"}]
    answer = await ask_ai_notool(messages, reasoning_effort="low")
    print(answer.content)


if __name__ == "__main__":
    asyncio.run(_main())
