# Copyright (C) 2026 Mason 朱懿
"""选词：按分数取 Top N 与按分数概率抽样。"""
import pytest

from src.core import schema, select

pytestmark = pytest.mark.unit


def _scored_items():
    return [{**schema.new_item(f"w{i}", f"词{i}"), schema.SCORE_KEY: float(i)}
            for i in range(1, 6)]


def test_select_items_takes_top_n_by_score():
    picked = select.select_items(_scored_items(), 3)
    assert [item["en"] for item in picked] == ["w5", "w4", "w3"]


def test_select_items_sampling_count_and_descending_order():
    sampled = select.select_items(_scored_items(), 2, pool_num=5)
    assert len(sampled) == 2
    scores = [item[schema.SCORE_KEY] for item in sampled]
    assert scores == sorted(scores, reverse=True)
