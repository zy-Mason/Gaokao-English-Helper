# Copyright (C) 2026 Mason 朱懿
"""中文默写版白盒：加粗片段带语境翻译映射、按段落取上下文、复用词汇清单与中文替换横线。"""
import json
from pathlib import Path

import pytest

from src.flows import dictation
from src.infra import paths

pytestmark = pytest.mark.unit


def _write_vocab(md_path: Path, payload: str) -> None:
    Path(paths.vocab_json_path(str(md_path))).write_text(payload, encoding="utf-8")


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
    with pytest.raises(ValueError):
        dictation._build_mapping(entries, [{"zh": "甲"}, bad_item])


def test_bold_entries_keeps_each_paragraph_as_context():
    text = "We will **run** for president.\n\nShe helped **run** a newspaper."
    assert dictation._bold_entries(text) == [
        ("run", "We will **run** for president."),
        ("run", "She helped **run** a newspaper."),
    ]


def test_add_zh_blanks_replaces_bold_and_keeps_visible_char_length():
    text = "I **look forward to** the trip and **take off** soon **look forward to** it."
    assert dictation._add_zh_blanks(text, ["期待", "起飞", "期待"]) == (
        "I **期待** 1._______  the trip and **起飞** 2.____  soon "
        "**期待** 3._______  it."
    )


def test_add_zh_blanks_uses_translation_of_each_occurrence():
    text = "We will **run** for president.\n\nShe helped **run** a newspaper."
    out = dictation._add_zh_blanks(text, ["竞选", "经营"])
    assert "We will **竞选** 1.____  for president." in out
    assert "She helped **经营** 2.____  a newspaper." in out


def test_load_vocab_zh_returns_translations_in_occurrence_order(tmp_path):
    md_path = tmp_path / "story.md"
    _write_vocab(md_path, json.dumps({"items": [
        {"en": "RUN", "zh": " 竞选 "},
        {"en": "run", "zh": "经营"},
    ]}, ensure_ascii=False))
    occurrences = [("run", "We will **run** for president."),
                   ("run", "She helped **run** a newspaper.")]
    assert dictation._load_vocab_zh(str(md_path), occurrences) == ["竞选", "经营"]


def test_load_vocab_zh_returns_none_when_file_missing(tmp_path):
    md_path = tmp_path / "story.md"
    occurrences = [("run", "We will **run** for president.")]
    assert dictation._load_vocab_zh(str(md_path), occurrences) is None


@pytest.mark.parametrize("payload", [
    "not json",
    json.dumps({"items": [{"en": "run", "zh": "竞选"}]}),  # 条数不符
    json.dumps({"items": [{"en": "Run", "zh": "竞选"}, {"en": "walk", "zh": "走"}]}),
    json.dumps({"items": [{"en": "run", "zh": "  "}, {"en": "run", "zh": "经营"}]}),
    json.dumps({"items": ["run", {"en": "run", "zh": "经营"}]}),
    json.dumps(["run", "walk"]),
])
def test_load_vocab_zh_returns_none_when_file_unusable(tmp_path, payload):
    md_path = tmp_path / "story.md"
    _write_vocab(md_path, payload)
    occurrences = [("run", "We will **run** for president."),
                   ("run", "She helped **run** a newspaper.")]
    assert dictation._load_vocab_zh(str(md_path), occurrences) is None
