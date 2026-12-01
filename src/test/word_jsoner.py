# Copyright (C) 2026 Mason 朱懿
"""手动调试：把一段 OCR 文本转成词条 JSON，验证 aijsoner 的输出格式。

需要环境变量 DEEPSEEK_API_KEY。运行：python src/test/word_jsoner.py
"""
import asyncio
import sys
from pathlib import Path

# 允许直接运行本文件：把 src 加入 sys.path，才能 import llm / flows / core
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from flows.ocr import aijsoner  # noqa: E402

from samples import SAMPLE_OCR_TEXT  # noqa: E402


async def _main() -> None:
    print(await aijsoner(SAMPLE_OCR_TEXT))


if __name__ == "__main__":
    asyncio.run(_main())
