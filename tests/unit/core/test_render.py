# Copyright (C) 2026 Mason 朱懿
"""渲染：词条列表拼成写故事用的 user 消息文本。"""
import pytest

from src.core import render, schema

pytestmark = pytest.mark.unit


def test_render_joins_en_zh_score():
    scored = {**schema.new_item("apple", "苹果"), schema.SCORE_KEY: 8.5}
    assert render.render({schema.ITEMS_KEY: [scored]}) == "apple 苹果 8.5\n"
