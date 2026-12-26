# Copyright (C) 2026 Mason 朱懿
"""提示词配置：按 key 独立覆盖，空白不覆盖；故事人名候选池完全替换；全局状态由 conftest 自动复原。"""
import re

import pytest

from src.llm.prompts import (
    PROMPT_DEFAULTS,
    STORY_NAMES,
    STORY_NAMES_PLACEHOLDER,
    STORY_VOCAB_PROMPT,
    build_story_messages,
    configure_prompts,
    configure_story_names,
    get_prompt,
    get_story_names,
)

pytestmark = pytest.mark.unit


def test_override_applies_per_key():
    configure_prompts({"story_maker": "自定义故事提示词"})
    assert get_prompt("story_maker") == "自定义故事提示词"
    assert get_prompt("ranker") == PROMPT_DEFAULTS["ranker"]


def test_blank_override_keeps_builtin():
    configure_prompts({"story_maker": "自定义故事提示词"})
    configure_prompts({"story_maker": "  "})
    assert get_prompt("story_maker") == PROMPT_DEFAULTS["story_maker"]


def test_unknown_prompt_override_raises_value_error():
    with pytest.raises(ValueError):
        configure_prompts({"unknown": "x"})


def test_unknown_prompt_name_raises_key_error():
    with pytest.raises(KeyError):
        get_prompt("unknown")


def test_new_configure_resets_previous_override():
    configure_prompts({"story_maker": "自定义故事"})
    configure_prompts({"ranker": "自定义打分"})
    assert get_prompt("story_maker") == PROMPT_DEFAULTS["story_maker"]
    assert get_prompt("ranker") == "自定义打分"


def test_builtin_prompts_are_non_empty_strings():
    for name in PROMPT_DEFAULTS:
        value = get_prompt(name)
        assert isinstance(value, str) and value.strip()


def test_story_vocab_prompt_is_fixed_and_not_configurable():
    assert isinstance(STORY_VOCAB_PROMPT, str) and STORY_VOCAB_PROMPT.strip()
    assert "story_vocab" not in PROMPT_DEFAULTS
    with pytest.raises(ValueError):
        configure_prompts({"story_vocab": "自定义词汇清单"})


def test_story_names_pool_covers_all_candidates_once():
    assert len(STORY_NAMES) == len(set(STORY_NAMES)) == 17
    for name in ("Mark", "Steven", "Sunny", "Juli", "Bryce", "Jenny", "Nick"):
        assert name in STORY_NAMES


def test_configure_story_names_replaces_pool_without_mutating_builtin():
    original = STORY_NAMES
    configure_story_names(["  Alice ", "Bob", "Alice"])
    assert get_story_names() == ("Alice", "Bob")
    assert STORY_NAMES == original


def test_configure_story_names_empty_falls_back_to_builtin():
    configure_story_names(["Alice"])
    configure_story_names([])
    assert get_story_names() == STORY_NAMES


def test_configure_story_names_replaces_previous_config():
    configure_story_names(["Alice"])
    configure_story_names(["Bob"])
    assert get_story_names() == ("Bob",)


def test_story_prompt_keeps_names_out_of_system_text():
    prompt = PROMPT_DEFAULTS["story_maker"]
    assert STORY_NAMES_PLACEHOLDER not in prompt
    # 高频名字 Lucy 不应硬编码在模板里，名单由 build_story_messages 按次注入
    assert "Lucy" not in prompt


def test_build_story_messages_puts_sampled_names_in_user_message():
    chosen = ["Lucy", "Helen", "Ray", "Mason", "Triston", "Mark"]
    messages = build_story_messages(chosen, "词条列表")

    assert [item["role"] for item in messages] == ["system", "user"]
    assert messages[0]["content"] == PROMPT_DEFAULTS["story_maker"]
    user = messages[1]["content"]
    assert ", ".join(chosen) in user
    assert user.endswith("词条列表")
    for name in STORY_NAMES:
        if name not in chosen:
            assert name not in user
        assert not re.search(rf"\b{re.escape(name)}\b", messages[0]["content"])


def test_build_story_messages_keeps_custom_prompt_and_adds_names_to_user():
    configure_prompts({"story_maker": "自定义提示词"})
    messages = build_story_messages(["Lucy"], "词条列表")

    assert messages[0]["content"] == "自定义提示词"
    assert "Lucy" in messages[1]["content"]


def test_build_story_messages_supports_placeholder_in_custom_prompt():
    configure_prompts({"story_maker": "名单：{names}"})
    messages = build_story_messages(["Lucy", "Helen"], "词条列表")

    assert messages[0]["content"] == "名单：Lucy, Helen"
    assert messages[1]["content"] == "词条列表"
