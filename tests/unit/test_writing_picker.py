# Copyright (C) 2026 Mason 朱懿
"""写作表达整理：标签解析与落盘、按页一次请求、两列表格 md 生成与落盘边界。"""
import asyncio
import json
from pathlib import Path
from types import SimpleNamespace

import pytest

from src.core import schema, store
from src.flows import json_retry, writing_picker
from src.infra import paths

pytestmark = pytest.mark.unit


def _item(en: str, zh: str, tag: str | None = None,
          score: float | None = None) -> schema.WordItem:
    return {**schema.new_item(en, zh), schema.SCORE_KEY: score, schema.TAG_KEY: tag}


def _write(image_name: str, items: list[schema.WordItem]) -> str:
    """在 data/json 下写一个图片词条文件，返回其路径。"""
    path = paths.item_json_path(f"images/{image_name}")
    store.save_items(items, path)
    return path


@pytest.mark.parametrize(("raw", "expected"), [
    ("practical", "practical"),
    (" Continuation ", "continuation"),
    ("BOTH", "both"),
])
def test_parse_tag_accepts_known_values(raw, expected):
    assert writing_picker._parse_tag(raw) == expected


@pytest.mark.parametrize("raw", [None, "", "unknown", "应用文", "unimportant"])
def test_parse_tag_rejects_unknown_value(raw):
    with pytest.raises(ValueError, match="无法解析的标签"):
        writing_picker._parse_tag(raw)


def test_tag_page_sends_only_en_zh_and_accepts_subset_without_order(monkeypatch):
    captured = {}

    async def fake_retry(messages, expected, what, fields, max_attempts, parse,
                         expected_en=None, reasoning_effort="low"):
        captured.update(messages=messages, expected=expected, what=what,
                        fields=fields, max_attempts=max_attempts,
                        expected_en=expected_en,
                        reasoning_effort=reasoning_effort)
        sent = json.loads(messages[1]["content"])
        # 模型倒序返回部分词条、不输出 zh；未返回的 cat 在本地记为 unimportant
        return parse([
            {"en": sent[1]["en"], "tag": " Both "},
            {"en": sent[0]["en"], "tag": "practical"},
        ])

    monkeypatch.setattr(writing_picker, "ask_json_with_retry", fake_retry)
    items = [_item("apple", "苹果", tag="practical", score=8.0),
             _item("banana", "香蕉", tag="continuation", score=6.0),
             _item("cat", "猫")]

    tags = asyncio.run(writing_picker.tag_page(items))

    assert tags == ["practical", "both", "unimportant"]
    payload = json.loads(captured["messages"][1]["content"])
    assert payload == [{"en": "apple", "zh": "苹果"}, {"en": "banana", "zh": "香蕉"},
                       {"en": "cat", "zh": "猫"}]
    assert captured["expected"] is None
    assert captured["expected_en"] is None
    assert captured["what"] == "标签"
    assert captured["fields"] == "en、tag"
    assert captured["max_attempts"] == writing_picker.MAX_ATTEMPTS
    assert captured["reasoning_effort"] == "max"


def test_tag_page_retries_after_invalid_tag(monkeypatch):
    replies = [
        '{"items": [{"en": "apple", "tag": "bad"}]}',
        '{"items": [{"en": "apple", "tag": "practical"}]}',
    ]
    calls = []

    async def fake(messages, *args, **kwargs):
        calls.append(list(messages))
        return SimpleNamespace(content=replies[len(calls) - 1])

    monkeypatch.setattr(json_retry, "ask_ai_notool", fake)

    assert asyncio.run(writing_picker.tag_page([_item("apple", "苹果")])) == ["practical"]
    assert len(calls) == 2
    assert calls[1][-1]["role"] == "user"
    correction = calls[1][-1]["content"]
    assert "tag" in correction and "en、tag" in correction
    assert "原样输出全部" not in correction


def test_tag_page_retries_after_unknown_en(monkeypatch):
    replies = [
        '{"items": [{"en": "pear", "tag": "practical"}]}',
        '{"items": [{"en": "apple", "tag": "continuation"}]}',
    ]
    calls = []

    async def fake(messages, *args, **kwargs):
        calls.append(list(messages))
        return SimpleNamespace(content=replies[len(calls) - 1])

    monkeypatch.setattr(json_retry, "ask_ai_notool", fake)

    assert asyncio.run(writing_picker.tag_page([_item("apple", "苹果")])) == ["continuation"]
    assert len(calls) == 2
    assert "不在输入词条范围内" in calls[1][-1]["content"]


def test_tag_page_retries_after_empty_items_for_nonempty_input(monkeypatch):
    replies = [
        '{"items": []}',
        '{"items": [{"en": "apple", "tag": "practical"}]}',
    ]
    calls = []

    async def fake(messages, *args, **kwargs):
        calls.append(list(messages))
        return SimpleNamespace(content=replies[len(calls) - 1])

    monkeypatch.setattr(json_retry, "ask_ai_notool", fake)

    assert asyncio.run(writing_picker.tag_page([_item("apple", "苹果")])) == ["practical"]
    assert len(calls) == 2
    assert "items 为空" in calls[1][-1]["content"]


def test_tag_page_rejects_empty_items_after_max_attempts(monkeypatch):
    async def fake(messages, *args, **kwargs):
        return SimpleNamespace(content='{"items": []}')

    monkeypatch.setattr(json_retry, "ask_ai_notool", fake)
    with pytest.raises(ValueError, match="共尝试 3 次仍不合格：items 为空"):
        asyncio.run(writing_picker.tag_page([_item("apple", "苹果")]))


def test_tag_page_maps_matching_en_to_all_duplicate_items(monkeypatch):
    async def fake_retry(messages, expected, what, fields, max_attempts, parse,
                         expected_en=None, reasoning_effort="low"):
        return parse([{"en": " Apple ", "tag": "practical"}])

    monkeypatch.setattr(writing_picker, "ask_json_with_retry", fake_retry)
    items = [_item("apple", "苹果"), _item("Apple", "苹果公司"),
             _item("banana", "香蕉")]

    assert asyncio.run(writing_picker.tag_page(items)) == [
        "practical", "practical", "unimportant"]


def test_tag_page_retries_after_conflicting_duplicate_en(monkeypatch):
    replies = [
        '{"items": [{"en": "apple", "tag": "practical"}, '
        '{"en": "apple", "tag": "both"}]}',
        '{"items": [{"en": "apple", "tag": "both"}]}',
    ]
    calls = []

    async def fake(messages, *args, **kwargs):
        calls.append(list(messages))
        return SimpleNamespace(content=replies[len(calls) - 1])

    monkeypatch.setattr(json_retry, "ask_ai_notool", fake)

    assert asyncio.run(writing_picker.tag_page([_item("apple", "苹果")])) == ["both"]
    assert len(calls) == 2
    assert "冲突的标签" in calls[1][-1]["content"]


def test_tag_library_persists_tags_once_and_skips_on_rerun(workspace, monkeypatch):
    first = _write("a.jpg", [_item("apple", "苹果", score=8.0),
                             _item("banana", "香蕉")])
    second = _write("b.jpg", [_item("cat", "猫")])
    calls: list[list[str]] = []

    async def fake_tag_page(items: list[schema.WordItem]) -> list[str]:
        calls.append([item[schema.EN_KEY] for item in items])
        return ["continuation" if item[schema.EN_KEY] == "cat" else "practical"
                for item in items]

    monkeypatch.setattr(writing_picker, "tag_page", fake_tag_page)

    items = asyncio.run(writing_picker.tag_library())

    # 每页一组、只请求一次；en/zh/score 保持不变，只写回 tag
    assert sorted(calls) == [["apple", "banana"], ["cat"]]
    assert [item[schema.TAG_KEY] for item in items] == [
        "practical", "practical", "continuation"]
    saved_first = store.load_items(first)
    assert [item[schema.TAG_KEY] for item in saved_first] == ["practical", "practical"]
    assert [item[schema.SCORE_KEY] for item in saved_first] == [8.0, None]
    saved_second = store.load_items(second)
    assert [item[schema.TAG_KEY] for item in saved_second] == ["continuation"]

    async def fail(items: list[schema.WordItem]) -> list[str]:
        raise AssertionError("已打标签的词条不应再请求模型")

    monkeypatch.setattr(writing_picker, "tag_page", fail)
    again = asyncio.run(writing_picker.tag_library())
    assert all(schema.has_tag(item) for item in again)


def test_tag_library_only_requests_untagged_items_in_page(workspace, monkeypatch):
    path = _write("a.jpg", [_item("apple", "苹果", tag=" Practical "),
                            _item("banana", "香蕉", tag="bad")])
    seen: list[list[str]] = []

    async def fake_tag_page(items: list[schema.WordItem]) -> list[str]:
        seen.append([item[schema.EN_KEY] for item in items])
        return ["continuation" for _ in items]

    monkeypatch.setattr(writing_picker, "tag_page", fake_tag_page)
    items = asyncio.run(writing_picker.tag_library())

    assert seen == [["banana"]]
    assert [item[schema.TAG_KEY] for item in items] == [" Practical ", "continuation"]
    assert [item[schema.TAG_KEY] for item in store.load_items(path)] == [
        " Practical ", "continuation"]


def test_tag_library_skips_failed_page_and_keeps_other(workspace, monkeypatch, capsys):
    bad = _write("a.jpg", [_item("apple", "苹果")])
    good = _write("b.jpg", [_item("banana", "香蕉")])

    async def fake_tag_page(items: list[schema.WordItem]) -> list[str]:
        if items[0][schema.EN_KEY] == "apple":
            raise RuntimeError("模型超时")
        return ["continuation" for _ in items]

    monkeypatch.setattr(writing_picker, "tag_page", fake_tag_page)
    items = asyncio.run(writing_picker.tag_library())

    assert [item.get(schema.TAG_KEY) for item in items] == [None, "continuation"]
    assert store.load_items(bad)[0].get(schema.TAG_KEY) is None
    assert store.load_items(good)[0][schema.TAG_KEY] == "continuation"
    assert "标签请求失败，跳过" in capsys.readouterr().out


def test_tag_library_skips_result_with_wrong_length(workspace, monkeypatch, capsys):
    first = _write("a.jpg", [_item("apple", "苹果"), _item("banana", "香蕉")])
    second = _write("b.jpg", [_item("cat", "猫")])

    async def fake_tag_page(items: list[schema.WordItem]) -> list[str]:
        if items[0][schema.EN_KEY] == "apple":
            return ["practical"]
        return ["continuation" for _ in items]

    monkeypatch.setattr(writing_picker, "tag_page", fake_tag_page)
    items = asyncio.run(writing_picker.tag_library())

    assert [item.get(schema.TAG_KEY) for item in items] == [None, None, "continuation"]
    assert [item.get(schema.TAG_KEY) for item in store.load_items(first)] == [None, None]
    assert store.load_items(second)[0][schema.TAG_KEY] == "continuation"
    assert "不一致" in capsys.readouterr().out


def test_tag_library_returns_empty_without_item_files(workspace, capsys):
    assert asyncio.run(writing_picker.tag_library()) == []
    assert "没有词条文件" in capsys.readouterr().out


def test_build_markdown_groups_both_into_both_sections_and_drops_unimportant():
    items = [
        _item("decidedly", "坚定地", tag="practical"),
        _item("be overwhelmed", "被淹没", tag="continuation"),
        _item("oil the wheels", "推动", tag="both"),
        _item("big", "大", tag="unimportant"),
        _item("untagged", "无标签"),
    ]

    text = writing_picker.build_markdown(items)

    assert "## 应用文（2 条）" in text
    assert "## 读后续写（2 条）" in text
    assert "| 中文 | English | 中文 | English |" in text
    assert "| :--- | ---: | :--- | ---: |" in text
    practical_part, continuation_part = text.split("## 读后续写", 1)
    assert "decidedly" in practical_part and "oil the wheels" in practical_part
    assert "be overwhelmed" not in practical_part
    assert "be overwhelmed" in continuation_part and "oil the wheels" in continuation_part
    assert "decidedly" not in continuation_part
    assert "big" not in text and "untagged" not in text


def test_build_markdown_pairs_two_entries_per_row_and_leaves_empty_cells():
    items = [
        _item("a", "一", tag="practical"),
        _item("b", "二", tag="practical"),
        _item("c", "三", tag="practical"),
    ]

    lines = [line for line in writing_picker.build_markdown(items).splitlines()
             if line.startswith("|")]

    assert lines == [
        "| 中文 | English | 中文 | English |",
        "| :--- | ---: | :--- | ---: |",
        "| 一 | a | 二 | b |",
        "| 三 | c |  |  |",
    ]


def test_build_markdown_normalizes_persisted_tag_case_and_whitespace():
    items = [
        _item("decidedly", "坚定地", tag=" Practical "),
        _item("oil the wheels", "推动", tag="BOTH"),
    ]

    text = writing_picker.build_markdown(items)

    assert "## 应用文（2 条）" in text
    assert "## 读后续写（1 条）" in text
    assert "decidedly" in text and "oil the wheels" in text


def test_build_markdown_escapes_table_and_html_special_chars():
    items = [_item("a<b>&c|d", "甲|乙\n丙", tag="practical")]

    text = writing_picker.build_markdown(items)

    assert "| 甲\\|乙 丙 | a&lt;b&gt;&amp;c\\|d |  |  |" in text


def test_build_markdown_deduplicates_same_pair_within_section():
    items = [
        _item("a", "一", tag="practical"),
        _item("a", "一", tag="practical"),
        _item("a", "一", tag="both"),
    ]

    text = writing_picker.build_markdown(items)

    assert "## 应用文（1 条）" in text
    assert "## 读后续写（1 条）" in text
    assert text.count("| 一 | a |") == 2


@pytest.mark.parametrize("items", [
    [],
    [_item("big", "大", tag="unimportant")],
    [_item("apple", "苹果")],
])
def test_build_markdown_returns_empty_without_renderable_items(items):
    assert writing_picker.build_markdown(items) == ""


def test_writing_to_pdf_writes_md_and_pdf_with_extra_style(monkeypatch, workspace):
    items = [_item("decidedly", "坚定地", tag="practical")]
    calls: list[tuple[str, str]] = []

    async def fake_library() -> list[schema.WordItem]:
        return items

    def fake_pdf(md_path: str, extra_style_sheet: str = "") -> str:
        calls.append((md_path, extra_style_sheet))
        pdf_path = Path(paths.pdf_dir()) / (Path(md_path).stem + ".pdf")
        pdf_path.write_bytes(b"%PDF")
        return str(pdf_path)

    monkeypatch.setattr(writing_picker, "tag_library", fake_library)
    monkeypatch.setattr(writing_picker, "md_to_pdf", fake_pdf)

    result = asyncio.run(writing_picker.writing_to_pdf())

    assert result is not None
    md_path, pdf_path = result
    assert Path(md_path).parent == Path(paths.md_dir())
    assert Path(md_path).name.startswith("writing_")
    assert Path(pdf_path).parent == Path(paths.pdf_dir())
    assert Path(pdf_path).name == Path(md_path).stem + ".pdf"
    content = Path(md_path).read_text(encoding="utf-8")
    assert "| 坚定地 | decidedly |  |  |" in content
    assert len(calls) == 1
    assert "table-layout: fixed" in calls[0][1]


def test_writing_to_pdf_skips_empty_library(monkeypatch, workspace):
    async def fake_library() -> list[schema.WordItem]:
        return []

    monkeypatch.setattr(writing_picker, "tag_library", fake_library)
    assert asyncio.run(writing_picker.writing_to_pdf()) is None
    assert list(Path(paths.md_dir()).iterdir()) == []


def test_writing_to_pdf_skips_when_all_unimportant(monkeypatch, workspace, capsys):
    async def fake_library() -> list[schema.WordItem]:
        return [_item("big", "大", tag="unimportant")]

    monkeypatch.setattr(writing_picker, "tag_library", fake_library)
    assert asyncio.run(writing_picker.writing_to_pdf()) is None
    assert "没有可整理的写作表达" in capsys.readouterr().out
    assert list(Path(paths.md_dir()).iterdir()) == []
