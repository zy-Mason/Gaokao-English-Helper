# Copyright (C) 2026 Mason 朱懿
"""中文默写版纯函数：加粗片段翻译映射与中文替换横线；落盘流程见 tests/integration。"""
import pytest

from src.flows import dictation

pytestmark = pytest.mark.unit


def test_build_mapping_pairs_phrases_in_order():
    phrases = ["look forward to", "take off"]
    items = [{"en": "look forward to", "zh": " 期待 "},
             {"en": "take off", "zh": "起飞"}]
    assert dictation._build_mapping(phrases, items) == {
        "look forward to": "期待", "take off": "起飞"}


@pytest.mark.parametrize("bad_item", [{"zh": "   "}, {}, {"zh": None}])
def test_build_mapping_rejects_missing_translation(bad_item):
    with pytest.raises(ValueError, match="第 2 项缺少中文译文"):
        dictation._build_mapping(["a", "b"], [{"zh": "甲"}, bad_item])


def test_add_zh_blanks_replaces_bold_and_keeps_visible_char_length():
    text = "I **look forward to** the trip and **take off** soon **look forward to** it."
    mapping = {"look forward to": "期待", "take off": "起飞"}
    assert dictation._add_zh_blanks(text, mapping) == (
        "I **期待** 1._______  the trip and **起飞** 2.____  soon "
        "**期待** 3._______  it."
    )
