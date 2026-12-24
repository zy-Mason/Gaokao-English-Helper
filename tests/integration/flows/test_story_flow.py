# Copyright (C) 2026 Mason 朱懿
"""写故事流程：跨文件汇总选词，以及每篇只把随机抽到的 6 个人名交给模型。"""
import asyncio
import os
import re

import pytest

from src.core import schema, store
from src.flows import story
from src.infra import paths
from src.llm.prompts import STORY_NAME_SAMPLE, STORY_NAMES, STORY_NAMES_PLACEHOLDER

pytestmark = pytest.mark.integration


def _write(image_name: str, items: list[schema.WordItem]) -> str:
    path = paths.item_json_path(f"images/{image_name}")
    store.save_items(items, path)
    return path


def _capture_draft(monkeypatch) -> list[list[str]]:
    """替换 draft_story，只记录每篇选中的英文词条，不调模型也不写文件。"""
    captured: list[list[str]] = []

    async def fake(top_items: list[schema.WordItem], tag: str = "") -> str:
        captured.append([item[schema.EN_KEY] for item in top_items])
        return os.path.join(paths.md_dir(), f"story{tag}.md")

    monkeypatch.setattr(story, "draft_story", fake)
    return captured


def test_make_stories_pools_items_from_all_files(workspace, monkeypatch):
    _write("a.jpg", [{**schema.new_item("low", "低"), schema.SCORE_KEY: 2.0}])
    _write("b.jpg", [{**schema.new_item("high", "高"), schema.SCORE_KEY: 9.0}])
    captured = _capture_draft(monkeypatch)

    mdpaths = asyncio.run(story.make_stories(2))

    assert captured == [["high", "low"]]
    assert mdpaths == [os.path.join(paths.md_dir(), "story.md")]


def test_make_stories_picks_by_score_across_files(workspace, monkeypatch):
    _write("a.jpg", [{**schema.new_item("low", "低"), schema.SCORE_KEY: 2.0}])
    _write("b.jpg", [{**schema.new_item("high", "高"), schema.SCORE_KEY: 9.0}])
    _write("c.jpg", [{**schema.new_item("mid", "中"), schema.SCORE_KEY: 5.0}])
    captured = _capture_draft(monkeypatch)

    asyncio.run(story.make_stories(2, pool_num=2))

    assert captured == [["high", "mid"]]


def test_draft_story_picks_six_names_from_pool(workspace, monkeypatch):
    """每篇故事只把随机抽到的 6 个人名喂给模型，其余候选名不进入提示词。"""
    captured: list[dict[str, str]] = []
    chosen = ["Lucy", "Helen", "Ray", "Mason", "Triston", "Mark"]
    sample_calls: list[tuple[tuple[str, ...], int]] = []

    def fake_sample(population, k):
        sample_calls.append((tuple(population), k))
        return list(chosen)

    class _Answer:
        content = "# story"

    async def fake_ask(messages, reasoning_effort="high"):
        captured.extend(messages)
        return _Answer()

    monkeypatch.setattr(story.random, "sample", fake_sample)
    monkeypatch.setattr(story, "ask_ai_notool", fake_ask)

    asyncio.run(story.draft_story([schema.new_item("high", "高")]))

    assert sample_calls == [(STORY_NAMES, STORY_NAME_SAMPLE)]
    system = captured[0]["content"]
    user = captured[1]["content"]
    assert STORY_NAMES_PLACEHOLDER not in system
    assert ", ".join(chosen) in user
    for name in STORY_NAMES:
        if name not in chosen:
            assert name not in user
        assert not re.search(rf"\b{re.escape(name)}\b", system)
