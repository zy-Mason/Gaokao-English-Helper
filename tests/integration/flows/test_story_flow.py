# Copyright (C) 2026 Mason 朱懿
"""写故事流程：跨文件汇总选词，以及每篇只把随机抽到的 6 个人名交给模型。"""
import asyncio
import json
import os
import re
from pathlib import Path
from types import SimpleNamespace

import pytest

from src.core import schema, store
from src.flows import json_retry, story
from src.infra import paths
from src.llm.prompts import (STORY_NAME_SAMPLE, STORY_NAMES,
                             STORY_NAMES_PLACEHOLDER, STORY_VOCAB_PROMPT,
                             configure_story_names)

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


def test_draft_story_uses_configured_story_names(workspace, monkeypatch):
    """settings 覆盖人名候选池后，抽样范围与 user 消息都只使用覆盖名单。"""
    configure_story_names(["Alice", "Bob"])
    captured: list[dict[str, str]] = []
    sample_calls: list[tuple[tuple[str, ...], int]] = []

    def fake_sample(population, k):
        sample_calls.append((tuple(population), k))
        return list(population[:k])

    class _Answer:
        content = "# story"

    async def fake_ask(messages, reasoning_effort="high"):
        captured.extend(messages)
        return _Answer()

    monkeypatch.setattr(story.random, "sample", fake_sample)
    monkeypatch.setattr(story, "ask_ai_notool", fake_ask)

    asyncio.run(story.draft_story([schema.new_item("high", "高")]))

    assert sample_calls == [(("Alice", "Bob"), 2)]
    assert "Alice, Bob" in captured[1]["content"]
    for name in STORY_NAMES:
        assert name not in captured[1]["content"]


def _fake_turns(monkeypatch, story_text: str, vocab_replies: list[str]):
    """替换两轮模型调用：第一轮返回故事，第二轮依次返回给定的词汇清单回复。"""
    story_calls: list[list[dict[str, str]]] = []
    vocab_calls: list[list[dict[str, str]]] = []

    async def fake_story(messages, *args, **kwargs):
        story_calls.append([dict(message) for message in messages])
        return SimpleNamespace(content=story_text)

    async def fake_vocab(messages, *args, **kwargs):
        vocab_calls.append([dict(message) for message in messages])
        return SimpleNamespace(content=vocab_replies[min(len(vocab_calls), len(vocab_replies)) - 1])

    monkeypatch.setattr(story, "ask_ai_notool", fake_story)
    monkeypatch.setattr(json_retry, "ask_ai_notool", fake_vocab)
    return story_calls, vocab_calls


def test_draft_story_requests_vocab_in_next_turn_and_writes_json(workspace, monkeypatch):
    story_text = "He will **run** for president.\n\nShe helped **run** a paper."
    vocab_reply = json.dumps({"items": [
        {"en": "run", "zh": "竞选"},
        {"en": "run", "zh": "经营"},
    ]}, ensure_ascii=False)
    story_calls, vocab_calls = _fake_turns(monkeypatch, story_text, [vocab_reply])

    mdpath = asyncio.run(story.draft_story([schema.new_item("run", "经营")]))

    valid_path = Path(mdpath)
    section = (
        "\n\n## 词汇清单（2 条）\n\n"
        "| 中文 | English | 中文 | English |\n"
        "| :--- | ---: | :--- | ---: |\n"
        "| 竞选 | run | 经营 | run |\n"
    )
    assert valid_path.read_text(encoding="utf-8") == story_text + section
    story_path = paths.story_json_path(mdpath)
    assert json.loads(Path(story_path).read_text(encoding="utf-8")) == {
        "story": story_text,
        "items": [
            {"en": "run", "zh": "竞选"},
            {"en": "run", "zh": "经营"},
        ],
    }
    assert len(story_calls) == 1 and len(vocab_calls) == 1
    assert len(story_calls[0]) == 2  # 第一轮只有 story_maker 的 system 与 user 词条消息
    first_turn = vocab_calls[0]
    assert first_turn[:2] == story_calls[0]
    assert first_turn[-2] == {"role": "assistant", "content": story_text}
    assert first_turn[-1] == {"role": "user", "content": STORY_VOCAB_PROMPT}


@pytest.mark.parametrize("bad_items", [
    [{"en": "run", "zh": "竞选"}],  # 少一项
    [{"en": "run", "zh": "竞选"}, {"en": "save the day", "zh": "挽救局面"},
     {"en": "extra", "zh": "多余"}],  # 多一项
    [{"en": "save the day", "zh": "挽救局面"}, {"en": "run", "zh": "竞选"}],  # 顺序错
    [{"en": "run", "zh": "竞选"}, {"en": "save the day", "zh": "  "}],  # 缺译文
    [{"en": "run", "zh": "竞选"}, {"en": "save the world", "zh": "挽救世界"}],  # 英文被改写
])
def test_draft_story_retries_until_vocab_matches_bold_sequence(workspace, monkeypatch, bad_items):
    story_text = "He will **run** for the team and **save the day**."
    good_reply = json.dumps({"items": [
        {"en": "run", "zh": "竞选"},
        {"en": "save the day", "zh": "挽救局面"},
    ]}, ensure_ascii=False)
    bad_reply = json.dumps({"items": bad_items}, ensure_ascii=False)
    _, vocab_calls = _fake_turns(monkeypatch, story_text, [bad_reply, good_reply])

    mdpath = asyncio.run(story.draft_story([schema.new_item("run", "经营")]))

    assert len(vocab_calls) == 2
    # 重发时把上一次回答和纠正要求接回同一对话
    assert vocab_calls[1][-2] == {"role": "assistant", "content": bad_reply}
    assert vocab_calls[1][-1]["role"] == "user"
    saved = json.loads(Path(paths.story_json_path(mdpath)).read_text(encoding="utf-8"))
    assert saved["story"] == story_text
    assert [item["zh"] for item in saved["items"]] == ["竞选", "挽救局面"]


def test_draft_story_reports_all_vocab_problems_in_one_retry(workspace, monkeypatch):
    """清单有多处问题时，在同一条纠正消息里全部说明，模型可一次改完。"""
    story_text = "He will **run** for the team and **save the day**."
    bad_reply = json.dumps({"items": [
        {"en": "run", "zh": ""},
        {"en": "save the world", "zh": " "},
        {"en": "extra", "zh": "多余"},
    ]}, ensure_ascii=False)
    good_reply = json.dumps({"items": [
        {"en": "run", "zh": "竞选"},
        {"en": "save the day", "zh": "挽救局面"},
    ]}, ensure_ascii=False)
    _, vocab_calls = _fake_turns(monkeypatch, story_text, [bad_reply, good_reply])

    mdpath = asyncio.run(story.draft_story([schema.new_item("run", "经营")]))

    assert len(vocab_calls) == 2
    correction = vocab_calls[1][-1]["content"]
    assert "你返回了 3 项" in correction
    assert "第 1 项缺少中文译文" in correction
    assert "第 2 项英文与正文加粗不一致" in correction
    assert "第 2 项缺少中文译文" in correction
    assert "第 3 项是多余的" in correction
    saved = json.loads(Path(paths.story_json_path(mdpath)).read_text(encoding="utf-8"))
    assert saved["story"] == story_text
    assert [item["zh"] for item in saved["items"]] == ["竞选", "挽救局面"]


def test_draft_story_keeps_story_when_vocab_retry_exhausted(workspace, monkeypatch):
    story_text = "He will **run** for president."
    bad_reply = json.dumps({"items": []}, ensure_ascii=False)
    _, vocab_calls = _fake_turns(monkeypatch, story_text, [bad_reply])

    with pytest.raises(ValueError):
        asyncio.run(story.draft_story([schema.new_item("run", "经营")]))

    assert len(vocab_calls) == 3
    md_files = list(Path(paths.md_dir()).glob("*.md"))
    assert len(md_files) == 1
    assert md_files[0].read_text(encoding="utf-8") == story_text
    assert list(Path(paths.story_json_dir()).glob("*.json")) == []


def test_draft_story_skips_vocab_request_when_no_bold(workspace, monkeypatch):
    story_calls, vocab_calls = _fake_turns(monkeypatch, "# story without bold", [])

    mdpath = asyncio.run(story.draft_story([schema.new_item("run", "经营")]))

    assert len(story_calls) == 1 and vocab_calls == []
    assert json.loads(Path(paths.story_json_path(mdpath)).read_text(
        encoding="utf-8")) == {"story": "# story without bold", "items": []}
    assert Path(mdpath).read_text(encoding="utf-8") == "# story without bold"
