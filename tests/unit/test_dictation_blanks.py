# Copyright (C) 2026 Mason 朱懿
"""默写版纯函数：加粗片段追加序号与横线长度；不碰磁盘，落盘流程见 tests/integration。"""
import pytest

from src.flows import dictation

pytestmark = pytest.mark.unit


def test_add_blanks_appends_index_and_underline():
    blanked = dictation.add_blanks("**Crowds jammed the entrance** to the door.")
    assert "1." in blanked and "__" in blanked


def test_blank_length_ignores_whitespace_and_has_minimum():
    assert dictation._blank_length("go") == 4
    assert dictation._blank_length("a b c") == 4
    assert dictation._blank_length("look forward to") == 7


def test_add_blanks_increments_numbers_and_uses_blank_length():
    text = "**go** and **look forward to** and **a b c**"
    assert dictation.add_blanks(text) == (
        "**go** 1.____  and **look forward to** 2._______  and **a b c** 3.____ ")
