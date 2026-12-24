# Copyright (C) 2026 Mason 朱懿
"""渲染：写故事输入文本、词汇清单表格与末尾区块的追加和剥离。"""
import pytest

from src.core import render, schema

pytestmark = pytest.mark.unit


def test_render_joins_en_zh_score():
    scored = {**schema.new_item("apple", "苹果"), schema.SCORE_KEY: 8.5}
    assert render.render({schema.ITEMS_KEY: [scored]}) == "apple 苹果 8.5\n"


def test_markdown_table_pairs_two_entries_per_row_and_leaves_empty_cells():
    items = [{"en": "a", "zh": "一"}, {"en": "b", "zh": "二"},
             {"en": "c", "zh": "三"}]
    assert render.markdown_table(items) == (
        "| 中文 | English | 中文 | English |\n"
        "| :--- | ---: | :--- | ---: |\n"
        "| 一 | a | 二 | b |\n"
        "| 三 | c |  |  |"
    )


def test_markdown_table_escapes_cells_and_keeps_each_occurrence():
    items = [{"en": "a<b>&c|d", "zh": "甲|乙\n丙"},
             {"en": "run", "zh": "竞选"}, {"en": "run", "zh": "经营"}]
    lines = render.markdown_table(items).splitlines()
    assert lines[2] == "| 甲\\|乙 丙 | a&lt;b&gt;&amp;c\\|d | 竞选 | run |"
    assert lines[3] == "| 经营 | run |  |  |"


def test_append_story_vocab_section_adds_heading_and_all_rows():
    story = "He will **run** for president.\n\nShe helped **run** a paper.\n"
    items = [{"en": "run", "zh": "竞选"}, {"en": "run", "zh": "经营"}]

    text = render.append_story_vocab_section(story, items)

    assert text == (
        "He will **run** for president.\n\nShe helped **run** a paper.\n\n"
        "## 词汇清单（2 条）\n\n"
        "| 中文 | English | 中文 | English |\n"
        "| :--- | ---: | :--- | ---: |\n"
        "| 竞选 | run | 经营 | run |\n"
    )
    # 词汇表不使用加粗，不会被默写扫描当成加粗目标
    assert "**" not in text.split("## 词汇清单", 1)[1]


@pytest.mark.parametrize("items", [[], ()])
def test_append_story_vocab_section_keeps_text_when_no_items(items):
    story = "# story"
    assert render.append_story_vocab_section(story, items) == story


def test_strip_story_vocab_section_restores_story_body():
    story = "He will **run** for president.\n\nShe helped **run** a paper."
    items = [{"en": "run", "zh": "竞选"}, {"en": "run", "zh": "经营"}]
    text = render.append_story_vocab_section(story, items)

    assert render.strip_story_vocab_section(text) == story
    assert render.strip_story_vocab_section(story) == story


@pytest.mark.parametrize("text", [
    "## 词汇清单（1 条）\n\n普通正文",
    "正文\n\n## 词汇清单（1 条）\n\n| 中文 | English | 中文 | English |\n"
    "| :--- | ---: | :--- | ---: |\n| 不是表格行 |",
    "正文\n\n## 其他标题\n\n| 中文 | English | 中文 | English |\n"
    "| :--- | ---: | :--- | ---: |\n| 一 | a |  |  |",
])
def test_strip_story_vocab_section_leaves_non_vocab_text_alone(text):
    assert render.strip_story_vocab_section(text) == text
