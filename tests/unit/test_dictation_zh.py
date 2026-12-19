# Copyright (C) 2026 Mason 朱懿
"""中文默写版纯函数：加粗片段带语境翻译映射与中文替换横线；落盘流程见 tests/integration。"""
import pytest

from src.flows import dictation

pytestmark = pytest.mark.unit


def test_build_mapping_pairs_phrases_in_order():
    entries = [("look forward to", "I look forward to the trip."),
               ("take off", "We take off at noon.")]
    items = [{"en": "look forward to", "zh": " 期待 "},
             {"en": "take off", "zh": "起飞"}]
    assert dictation._build_mapping(entries, items) == {
        ("look forward to", "I look forward to the trip."): "期待",
        ("take off", "We take off at noon."): "起飞"}


@pytest.mark.parametrize("bad_item", [{"zh": "   "}, {}, {"zh": None}])
def test_build_mapping_rejects_missing_translation(bad_item):
    entries = [("a", "ctx A"), ("b", "ctx B")]
    with pytest.raises(ValueError, match="第 2 项缺少中文译文"):
        dictation._build_mapping(entries, [{"zh": "甲"}, bad_item])


def test_bold_entries_keeps_each_paragraph_as_context():
    text = "We will **run** for president.\n\nShe helped **run** a newspaper."
    assert dictation._bold_entries(text) == [
        ("run", "We will **run** for president."),
        ("run", "She helped **run** a newspaper."),
    ]


def test_add_zh_blanks_replaces_bold_and_keeps_visible_char_length():
    text = "I **look forward to** the trip and **take off** soon **look forward to** it."
    mapping = {("look forward to", text): "期待", ("take off", text): "起飞"}
    assert dictation._add_zh_blanks(text, mapping) == (
        "I **期待** 1._______  the trip and **起飞** 2.____  soon "
        "**期待** 3._______  it."
    )


def test_add_zh_blanks_uses_translation_of_each_occurrence():
    text = "We will **run** for president.\n\nShe helped **run** a newspaper."
    mapping = {
        ("run", "We will **run** for president."): "竞选",
        ("run", "She helped **run** a newspaper."): "经营",
    }
    out = dictation._add_zh_blanks(text, mapping)
    assert "We will **竞选** 1.____  for president." in out
    assert "She helped **经营** 2.____  a newspaper." in out
