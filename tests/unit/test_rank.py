# Copyright (C) 2026 Mason 朱懿
"""打分纯函数：_parse_score 把模型返回的分数规范为 1-10 的整数。"""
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
    with pytest.raises(ValueError, match="无法解析的分数"):
        rank._parse_score(raw)
