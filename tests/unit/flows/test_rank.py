# Copyright (C) 2026 Mason 朱懿
"""打分流程：跨文件汇总打分与写回、全局 shuffle 分组、已打分跳过。"""
import asyncio
import json

import pytest

from src.core import schema, store
from src.flows import rank
from src.infra import paths

pytestmark = pytest.mark.unit


def _write(image_name: str, items: list[schema.WordItem]) -> str:
    """在 data/json 下写一个图片词条文件，返回其路径。"""
    path = paths.item_json_path(f"images/{image_name}")
    store.save_items(items, path)
    return path


def _fake_retry(monkeypatch, responder) -> list[list[str]]:
    """替换 rank 调用的公开容错入口，记录每批英文并返回 responder 给的分数。"""
    batches: list[list[str]] = []

    async def fake(messages, expected, what, fields, max_attempts, parse=None,
                   expected_en=None, reasoning_effort="low"):
        payload = json.loads(messages[1]["content"])
        names = [item[schema.EN_KEY] for item in payload]
        batches.append(names)
        return responder(names)

    monkeypatch.setattr(rank, "ask_json_with_retry", fake)
    return batches


def test_rank_library_writes_scores_back_to_each_file(workspace, monkeypatch):
    first = _write("a.jpg", [schema.new_item("apple", "苹果")])
    second = _write("b.jpg", [schema.new_item("banana", "香蕉")])
    _fake_retry(monkeypatch, lambda names: [8] * len(names))
    monkeypatch.setattr(rank, "ROUNDS", 1)

    items = asyncio.run(rank.rank_library())

    assert [item[schema.EN_KEY] for item in items] == ["apple", "banana"]
    assert [item[schema.SCORE_KEY] for item in store.load_items(first)] == [8.0]
    assert [item[schema.SCORE_KEY] for item in store.load_items(second)] == [8.0]


def test_rank_library_shuffles_across_files(workspace, monkeypatch):
    _write("a.jpg", [schema.new_item("a1", "一"), schema.new_item("a2", "二")])
    _write("b.jpg", [schema.new_item("b1", "三"), schema.new_item("b2", "四")])
    batches = _fake_retry(monkeypatch, lambda names: [9] * len(names))
    monkeypatch.setattr(rank, "ROUNDS", 1)
    monkeypatch.setattr(rank, "BATCH_SIZE", 3)
    # 固定打乱结果，让分组顺序可断言：全局列表跨文件切组，第一批混着两个文件的词条
    monkeypatch.setattr(rank.random, "shuffle", lambda seq: None)

    asyncio.run(rank.rank_library())

    assert batches == [["a1", "a2", "b1"], ["b2"]]


def test_rank_library_skips_items_with_scores(workspace, monkeypatch):
    _write("a.jpg", [{**schema.new_item("apple", "苹果"), schema.SCORE_KEY: 7.5}])

    def fail(names: list[str]) -> list[int]:
        raise AssertionError("已打分的词条不应再请求模型")

    _fake_retry(monkeypatch, fail)
    items = asyncio.run(rank.rank_library())
    assert [item[schema.SCORE_KEY] for item in items] == [7.5]


def test_rank_library_returns_empty_without_item_files(workspace):
    assert asyncio.run(rank.rank_library()) == []
