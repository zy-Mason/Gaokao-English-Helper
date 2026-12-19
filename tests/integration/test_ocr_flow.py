# Copyright (C) 2026 Mason 朱懿
"""OCR 编排与落盘：空目录不发请求；save_words 读-追加-写不覆盖已有词条。"""
import asyncio

import pytest

from src.core import schema, store
from src.flows import ocr
from src.infra import paths

pytestmark = pytest.mark.integration


def test_recognize_images_empty_dir_returns_none(workspace):
    assert asyncio.run(ocr.recognize_images()) is None


def test_save_words_appends_to_existing_items(workspace):
    words = paths.words_json_path()
    ocr.save_words([schema.new_item("apple", "苹果")], words)
    ocr.save_words([schema.new_item("banana", "香蕉")], words)
    items = store.load_items(words)
    assert [item[schema.EN_KEY] for item in items] == ["apple", "banana"]
    assert all(item[schema.SCORE_KEY] is None for item in items)
