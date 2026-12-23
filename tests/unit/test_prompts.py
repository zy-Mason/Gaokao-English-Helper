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


def test_builtin_prompts_keep_layout_and_context_rules():
    """OCR 拆词要合并被版面换行断开的意群；翻译要带语境，区分同一英文的不同意思。"""
    jsoner = get_prompt("jsoner")
    assert "换行" in jsoner and "合并" in jsoner
    translator = get_prompt("translator")
    assert "context" in translator and "语境" in translator
    assert "原样照抄" in translator


def test_story_names_pool_covers_all_candidates_once():
    assert len(STORY_NAMES) == len(set(STORY_NAMES)) == 17
    for name in ("Mark", "Steven", "Sunny", "Juli", "Bryce", "Jenny", "Nick"):
        assert name in STORY_NAMES


def test_story_prompt_holds_placeholder_instead_of_full_roster():
    prompt = PROMPT_DEFAULTS["story_maker"]
    line = next(item for item in prompt.splitlines()
                if item.startswith("All person names"))
    # 整份名单写在代码里，不硬编码进提示词；模型只看到当次抽到的几个
    assert "this list: {names}." in line
    for name in STORY_NAMES:
        assert name not in line
    assert "do not need to use every name" in line
    assert "may add a name of your own only when the story really needs it" in line


def test_build_story_prompt_fills_names_into_placeholder():
    prompt = build_story_prompt(["Lucy", "Mark", "Nick"])
    assert STORY_NAMES_PLACEHOLDER not in prompt
    assert "this list: Lucy, Mark, Nick." in prompt


def test_build_story_prompt_leaves_custom_override_untouched():
    configure_prompts({"story_maker": "自定义提示词"})
    assert build_story_prompt(["Lucy"]) == "自定义提示词"
