# Copyright (C) 2026 Mason 朱懿
"""写作表达整理模块白盒：模型标签字符串的规范化与非法值拒绝。"""
import pytest

from src.flows import writing_picker

pytestmark = pytest.mark.unit


@pytest.mark.parametrize(("raw", "expected"), [
    ("practical", "practical"),
    (" Continuation ", "continuation"),
    ("BOTH", "both"),
])
def test_parse_tag_accepts_known_values(raw, expected):
    assert writing_picker._parse_tag(raw) == expected


@pytest.mark.parametrize("raw", [None, "", "unknown", "应用文", "unimportant"])
def test_parse_tag_rejects_unknown_value(raw):
    with pytest.raises(ValueError):
        writing_picker._parse_tag(raw)
