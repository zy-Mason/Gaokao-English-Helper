# Copyright (C) 2026 Mason 朱懿
"""文本导入白盒：内部块拆分与去重辅助函数。"""
import pytest

from src.flows import text_import

pytestmark = pytest.mark.unit


def test_split_blocks_separates_blank_lines_and_headings():
    text = "para1 line1\npara1 line2\n\n# Head\nbody"
    assert text_import._split_blocks(text) == [
        "para1 line1\npara1 line2", "# Head\nbody"]


def test_hard_split_prefers_newline_then_space_then_hard_cut():
    assert text_import._hard_split("aaa\nbbb\nccc", 7) == ["aaa\nbbb", "ccc"]
    pieces = text_import._hard_split("aa bb cc dd", 5)
    assert all(len(piece) <= 5 for piece in pieces)
    assert pieces == ["aa bb", "cc dd"]


def test_dedupe_items_keeps_first_order_and_distinguishes_pairs():
    first = {"en": "run", "zh": "经营", "score": None, "tag": None}
    second = {"en": "run", "zh": "奔跑", "score": None, "tag": None}
    dup = {"en": "run", "zh": "经营", "score": 9, "tag": None}
    result = text_import._dedupe_items([first, second, dup])
    assert result == [first, second]
