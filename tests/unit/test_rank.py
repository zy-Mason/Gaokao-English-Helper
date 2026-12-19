# Copyright (C) 2026 Mason 朱懿
"""打分：分数归一化到 1–10，以及跨文件汇总打分与写回。"""
import asyncio

import pytest

from src.core import schema, store
from src.flows import rank
from src.infra import paths

pytestmark = pytest.mark.unit


def _write(workspace: str, image_name: str, items: list[schema.WordItem]) -> str:
    """在 data/json 下写一个图片词条文件，返回其路径。"""
    path = paths.item_json_path(f"images/{image_name}")
    store.save_items(items, path)
    return path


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


def test_rank_library_writes_scores_back_to_each_file(workspace, monkeypatch):
    first = _write(workspace, "a.jpg", [schema.new_item("apple", "苹果")])
    second = _write(workspace, "b.jpg", [schema.new_item("banana", "香蕉")])

    async def fake_batch(batch: list[schema.WordItem]) -> list[int]:
        return [8] * len(batch)

    monkeypatch.setattr(rank, "_score_batch", fake_batch)
    monkeypatch.setattr(rank, "ROUNDS", 1)

    items = asyncio.run(rank.rank_library())

    assert [item[schema.EN_KEY] for item in items] == ["apple", "banana"]
    assert [item[schema.SCORE_KEY] for item in store.load_items(first)] == [8.0]
    assert [item[schema.SCORE_KEY] for item in store.load_items(second)] == [8.0]


def test_rank_library_shuffles_across_files(workspace, monkeypatch):
    _write(workspace, "a.jpg", [schema.new_item("a1", "一"), schema.new_item("a2", "二")])
    _write(workspace, "b.jpg", [schema.new_item("b1", "三"), schema.new_item("b2", "四")])
    batches: list[list[str]] = []

    async def fake_batch(batch: list[schema.WordItem]) -> list[int]:
        batches.append([item[schema.EN_KEY] for item in batch])
        return [9] * len(batch)

    monkeypatch.setattr(rank, "_score_batch", fake_batch)
    monkeypatch.setattr(rank, "ROUNDS", 1)
    monkeypatch.setattr(rank, "BATCH_SIZE", 3)
    # 固定打乱结果，让分组顺序可断言：全局列表跨文件切组，第一批混着两个文件的词条
    monkeypatch.setattr(rank.random, "shuffle", lambda seq: None)

    asyncio.run(rank.rank_library())

    assert batches == [["a1", "a2", "b1"], ["b2"]]


def test_rank_library_skips_items_with_scores(workspace, monkeypatch):
    _write(workspace, "a.jpg", [{**schema.new_item("apple", "苹果"), schema.SCORE_KEY: 7.5}])

    async def fail(batch: list[schema.WordItem]) -> list[int]:
        raise AssertionError("已打分的词条不应再请求模型")

    monkeypatch.setattr(rank, "_score_batch", fail)
    items = asyncio.run(rank.rank_library())
    assert [item[schema.SCORE_KEY] for item in items] == [7.5]


def test_rank_library_returns_empty_without_item_files(workspace):
    assert asyncio.run(rank.rank_library()) == []
