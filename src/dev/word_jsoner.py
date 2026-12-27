# Copyright (C) 2026 Mason 朱懿
"""手动调试：把一段 OCR 文本转成词条列表，验证 aijsoner 的输出格式。

需要环境变量 DEEPSEEK_API_KEY。在仓库根目录运行：python -m src.dev.word_jsoner
"""
import asyncio

__all__ = []

# 相对导入要求本文件作为 src 包的子模块导入；被当脚本直接跑时 __package__ 为空
if __package__ in {None, ""}:
    raise SystemExit("请在仓库根目录用模块方式启动：python -m src.dev.word_jsoner")

from ..flows.ocr import aijsoner
from .samples import SAMPLE_OCR_TEXT


async def _main() -> None:
    """把示例 OCR 文本转成词条列表并打印，用于验证 aijsoner 的输出格式。

        Returns:
            无返回值，直接把转换结果打印到标准输出。
    """
    print(await aijsoner(SAMPLE_OCR_TEXT))


if __name__ == "__main__":
    asyncio.run(_main())
