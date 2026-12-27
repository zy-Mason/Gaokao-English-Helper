# Copyright (C) 2026 Mason 朱懿
"""手动调试：验证模型连通性与 ask_ai_notool 的基本调用。

需要环境变量 DEEPSEEK_API_KEY。在仓库根目录运行：python -m src.dev.ai
"""
import asyncio

__all__ = []

# 相对导入要求本文件作为 src 包的子模块导入；被当脚本直接跑时 __package__ 为空
if __package__ in {None, ""}:
    raise SystemExit("请在仓库根目录用模块方式启动：python -m src.dev.ai")

from ..llm.client import ask_ai_notool


async def _main() -> None:
    """向模型发送一条问候消息并打印回复内容，用于验证连通性。

        Returns:
            无返回值，直接把模型回复打印到标准输出。
    """
    messages = [{"role": "user", "content": "Hello, how are you?"}]
    answer = await ask_ai_notool(messages, reasoning_effort="low")
    print(answer.content)


if __name__ == "__main__":
    asyncio.run(_main())
