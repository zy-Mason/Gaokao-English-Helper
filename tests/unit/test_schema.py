# Copyright (C) 2026 Mason 朱懿
"""数据契约与 JSON 解析：schema 的纯函数行为。"""
import pytest

from src.core import schema

pytestmark = pytest.mark.unit


def test_new_item_starts_unscored_and_untagged():
    item = schema.new_item("apple", "苹果")
    assert item[schema.SCORE_KEY] is None
    assert item[schema.TAG_KEY] is None


def test_has_tag_only_accepts_known_values():
    item = schema.new_item("apple", "苹果")
    assert not schema.has_tag(item)
    assert schema.has_tag({**item, schema.TAG_KEY: "practical"})
    assert schema.has_tag({**item, schema.TAG_KEY: " Practical "})
    assert not schema.has_tag({**item, schema.TAG_KEY: "unknown"})


def test_normalize_tag_trims_and_lowercases():
    assert schema.normalize_tag(" Practical ") == "practical"
    assert schema.normalize_tag("BOTH") == "both"
    assert schema.normalize_tag(None) == ""


def test_has_score_distinguishes_scored_and_unscored():
    item = schema.new_item("apple", "苹果")
    assert not schema.has_score(item)
    assert schema.has_score({**item, schema.SCORE_KEY: 8.0})


def test_loads_object_strips_code_fence():
    fenced = '```json\n{"items": [{"en": "a", "zh": "阿"}]}\n```'
    assert schema.loads_object(fenced)[schema.ITEMS_KEY] == [{"en": "a", "zh": "阿"}]


def test_loads_object_raises_without_json():
    with pytest.raises(ValueError):
        schema.loads_object("这里没有 JSON")
