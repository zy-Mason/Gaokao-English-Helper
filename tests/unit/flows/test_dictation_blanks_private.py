# Copyright (C) 2026 Mason 朱懿
"""默写版白盒：横线长度按可见字符折算并保留最小值。"""
import pytest

from src.flows import dictation

pytestmark = pytest.mark.unit


def test_blank_length_ignores_whitespace_and_has_minimum():
    assert dictation._blank_length("go") == 4
    assert dictation._blank_length("a b c") == 4
    assert dictation._blank_length("look forward to") == 7
