# Copyright (C) 2026 Mason 朱懿
"""写故事选词：运行时汇总全部图片词条文件，高分取词与按概率抽词都跨文件。"""
import asyncio
import os

import pytest

from src.core import schema, store
from src.flows import story
from src.infra import paths
from src.llm.prompts import STORY_NAME_SAMPLE, STORY_NAMES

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
    """每篇故事只把随机抽到的 6 个人名喂给模型，完整名单不进入提示词。"""
    captured: list[dict[str, str]] = []

    class _Answer:
        content = "# story"

    async def fake_ask(messages, reasoning_effort="high"):
        captured.extend(messages)
        return _Answer()

    monkeypatch.setattr(story, "ask_ai_notool", fake_ask)

    asyncio.run(story.draft_story([schema.new_item("high", "高")]))

    system = captured[0]["content"]
    head = "should be chosen from this list: "
    names = system.split(head, 1)[1].split(".", 1)[0].split(", ")
    assert len(names) == STORY_NAME_SAMPLE == 6
    assert len(set(names)) == len(names)
    assert set(names) < set(STORY_NAMES)
    assert "may add a name of your own only when the story really needs it" in system
    assert "do not need to use every name" in system
