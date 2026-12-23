# Copyright (C) 2026 Mason 朱懿
"""提示词配置：按 key 独立覆盖，空白不覆盖；全局状态由 conftest 自动复原。"""
import pytest

from src.llm.prompts import (
    PROMPT_DEFAULTS,
    STORY_NAMES,
    STORY_NAMES_PLACEHOLDER,
    build_story_prompt,
    configure_prompts,
    get_prompt,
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


def test_story_names_pool_covers_all_candidates_once():
    assert len(STORY_NAMES) == len(set(STORY_NAMES)) == 17
    for name in ("Mark", "Steven", "Sunny", "Juli", "Bryce", "Jenny", "Nick"):
        assert name in STORY_NAMES


def test_story_prompt_uses_placeholder_instead_of_full_roster():
    prompt = PROMPT_DEFAULTS["story_maker"]
    assert STORY_NAMES_PLACEHOLDER in prompt
    # 高频名字 Lucy 不应硬编码在模板里，名单由 build_story_prompt 按次注入
    assert "Lucy" not in prompt


def test_build_story_prompt_fills_only_sampled_names():
    chosen = ["Lucy", "Helen", "Ray", "Mason", "Triston", "Mark"]
    prompt = build_story_prompt(chosen)
    assert STORY_NAMES_PLACEHOLDER not in prompt
    assert ", ".join(chosen) in prompt
    for name in STORY_NAMES:
        if name not in chosen:
            assert name not in prompt


def test_build_story_prompt_leaves_custom_override_untouched():
    configure_prompts({"story_maker": "自定义提示词"})
    assert build_story_prompt(["Lucy"]) == "自定义提示词"
