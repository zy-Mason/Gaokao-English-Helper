# Copyright (C) 2026 Mason 朱懿
"""打分模块白盒：模型分数解析归一化到 1–10。"""
import pytest

from src.flows import rank

pytestmark = pytest.mark.unit


@pytest.mark.parametrize(("raw", "expected"), [
    ("8", 8),
    (" 7.9 ", 7),
    ("10.0", 10),
    (0, 1),
    (11, 10),
    (-3, 1),
    (10, 10),
])
def test_parse_score_clamps_to_one_through_ten(raw, expected):
    assert rank._parse_score(raw) == expected


@pytest.mark.parametrize("raw", [None, "abc", ""])
def test_parse_score_rejects_unparseable_value(raw):
    with pytest.raises(ValueError):
        rank._parse_score(raw)
