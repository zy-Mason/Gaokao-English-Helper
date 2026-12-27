# Copyright (C) 2026 Mason 朱懿
"""手动调试：识别指定图片里的文字，验证 OCR 链路。

需要环境变量 DEEPSEEK_API_KEY。在仓库根目录用 -m 方式运行，图片路径来自命令行
第一个参数，没有参数时读环境变量 DSOCR_IMAGE，两者都没有就提示用法并退出。
"""
import asyncio
import os
import sys
from pathlib import Path

__all__ = []

# 相对导入要求本文件作为 src 包的子模块导入；被当脚本直接跑时 __package__ 为空
if __package__ in {None, ""}:
    raise SystemExit("请在仓库根目录用模块方式启动：python -m src.dev.dsocr <图片路径>")

from ..flows.ocr import dsocr

# 图片路径的环境变量名；命令行给了参数时以命令行为准
_IMAGE_ENV = "DSOCR_IMAGE"


def _resolve_image(args: list[str]) -> Path:
    """取要识别的图片：命令行第一个参数优先，其次环境变量 DSOCR_IMAGE。

        Args:
            args: 命令行参数列表，取第一个元素作为图片路径。

        Returns:
            存在的图片路径对象；缺少路径或文件不存在时抛 SystemExit。
    """
    raw = (args[0] if args else os.environ.get(_IMAGE_ENV, "")).strip()
    if not raw:
        raise SystemExit(
            "用法：python -m src.dev.dsocr <图片路径>\n"
            f"或先设置环境变量 {_IMAGE_ENV}=<图片路径>")
    path = Path(raw)
    if not path.is_file():
        raise SystemExit(f"图片不存在：{path}")
    return path


async def _main() -> None:
    """识别指定图片里的文字并打印结果，用于验证 OCR 链路。

        Returns:
            无返回值，直接把 OCR 文本打印到标准输出。
    """
    print(await dsocr(str(_resolve_image(sys.argv[1:]))))


if __name__ == "__main__":
    asyncio.run(_main())
