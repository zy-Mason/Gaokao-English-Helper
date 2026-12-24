# Copyright (C) 2026 Mason 朱懿
"""写故事白盒：词汇清单解析一次汇总全部问题并拒绝空字段。"""
import pytest

from src.flows import story

pytestmark = pytest.mark.unit


def test_parse_vocab_strips_fields_and_drops_extra_keys():
    items = [{"en": " run ", "zh": " 经营 ", "score": 9},
             {"en": "save the day", "zh": "挽救局面"}]
    assert story._parse_vocab(items, ["run", "save the day"]) == [
        {"en": "run", "zh": "经营"},
        {"en": "save the day", "zh": "挽救局面"},
    ]


@pytest.mark.parametrize("bad_item", [
    {"en": "run", "zh": "   "},
    {"en": "run"},
    {"zh": "经营"},
    {"en": "  ", "zh": "经营"},
])
def test_parse_vocab_rejects_missing_en_or_zh(bad_item):
    with pytest.raises(ValueError):
        story._parse_vocab([{"en": "run", "zh": "经营"}, bad_item],
                           ["run", "save the day"])


def test_parse_vocab_collects_all_problems_in_one_error():
    items = [
        {"en": "run", "zh": ""},
        {"en": "save the world", "zh": " "},
        {"en": "extra", "zh": "多余"},
    ]
    with pytest.raises(ValueError) as excinfo:
        story._parse_vocab(items, ["run", "save the day"])
    message = str(excinfo.value)
    assert "你返回了 3 项" in message
    assert "第 1 项缺少中文译文" in message
    assert "第 2 项英文与正文加粗不一致" in message
    assert "'save the day'" in message and "'save the world'" in message
    assert "第 2 项缺少中文译文" in message
    assert "第 3 项是多余的" in message


def test_parse_vocab_reports_missing_items_and_non_object_item():
    with pytest.raises(ValueError) as excinfo:
        story._parse_vocab(["run"], ["run", "save the day"])
    message = str(excinfo.value)
    assert "第 1 项不是对象" in message
    assert "还缺少：第 2 项 'save the day'" in message

    with pytest.raises(ValueError) as excinfo:
        story._parse_vocab([], ["run", "save the day"])
    message = str(excinfo.value)
    assert "还缺少：第 1 项 'run'、第 2 项 'save the day'" in message
