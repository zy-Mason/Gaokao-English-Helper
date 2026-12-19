# Copyright (C) 2026 Mason 朱懿
"""手动调试：识别同目录 test.jpg 里的文字，验证 OCR 链路。

需要环境变量 DEEPSEEK_API_KEY。在仓库根目录运行：python -m src.dev.dsocr
"""
import asyncio
from pathlib import Path

__all__ = ["IMAGE"]

# 相对导入要求本文件作为 src 包的子模块导入；被当脚本直接跑时 __package__ 为空
if __package__ in {None, ""}:
    raise SystemExit("请在仓库根目录用模块方式启动：python -m src.dev.dsocr")

from ..flows.ocr import dsocr

IMAGE = Path(__file__).resolve().parent / "test.jpg"


async def _main() -> None:
    print(await dsocr(str(IMAGE)))


if __name__ == "__main__":
    asyncio.run(_main())
