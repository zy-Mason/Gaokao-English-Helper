# Copyright (C) 2026 Mason 朱懿
"""OCR 编排：images 为空时应直接返回 None，不发任何模型请求。"""
import asyncio

from src.flows import ocr


def test_recognize_images_empty_dir_returns_none(workspace):
    assert asyncio.run(ocr.recognize_images()) is None
