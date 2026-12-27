# Copyright (C) 2026 Mason 朱懿
"""默写版落盘链路：从故事 json 读取原文，dictation 生成 _dictation.md、dictation_zh 按段落去重翻译后落盘并转 PDF。"""
import asyncio
import json
import os
from pathlib import Path

import pytest

from src.core import render
from src.flows import dictation
from src.infra import io, paths

pytestmark = pytest.mark.integration


def _write_story(md_path: Path, story: str,
                 items: list[dict[str, str]] | None = None,
                 md_text: str | None = None) -> None:
    """写入故事 md 与同名数据 json；md_text 可单独指定（如末尾混有词汇表的故事）。"""
    md_path.write_text(story if md_text is None else md_text, encoding="utf-8")
    Path(paths.story_json_path(str(md_path))).write_text(
        json.dumps({"story": story, "items": items or []}, ensure_ascii=False),
        encoding="utf-8",
    )


def test_dictation_writes_new_md_with_blanks(workspace, tmp_path):
    source = tmp_path / "story.md"
    body = "Before **look forward to** after."
    _write_story(source, body)

    result = dictation.dictation(str(source))
    assert Path(result).parent == Path(paths.md_dir())
    assert os.path.basename(result) == "story_dictation.md"
    content = Path(result).read_text(encoding="utf-8")
    assert "1." in content and "__" in content
    # 原故事文件保持不变，默写版另存为新文件
    assert source.read_text(encoding="utf-8") == body


def test_dictation_raises_when_source_missing(tmp_path):
    with pytest.raises(FileNotFoundError):
        dictation.dictation(str(tmp_path / "missing.md"))


def test_dictation_raises_when_story_json_missing(workspace, tmp_path):
    source = tmp_path / "story.md"
    source.write_text("Before **look forward to** after.", encoding="utf-8")
    with pytest.raises(FileNotFoundError):
        dictation.dictation(str(source))


def test_dictation_uses_json_story_text_instead_of_md(workspace, tmp_path):
    body = "Before **look forward to** after."
    table = render.append_story_vocab_section(
        body, [{"en": "look forward to", "zh": "期待"}])
    source = tmp_path / "story.md"
    _write_story(source, body, [{"en": "look forward to", "zh": "期待"}],
                 md_text=table)

    result = dictation.dictation(str(source))

    content = Path(result).read_text(encoding="utf-8")
    assert "1." in content and "__" in content
    assert "词汇清单" not in content and "| 中文 |" not in content
    # 原故事（含词汇表）保持不变
    assert source.read_text(encoding="utf-8") == table


def test_dictation_zh_deduplicates_phrases_and_writes_translated_md(
        monkeypatch, workspace, tmp_path):
    source = tmp_path / "story.md"
    content = "I **look forward to** the trip and **look forward to** it."
    _write_story(source, content)
    payloads: list[list[dict[str, str]]] = []

    async def fake_retry(messages, expected, what, fields, max_attempts,
                         parse=None, expected_en=None, reasoning_effort="low"):
        payload = json.loads(messages[1]["content"])
        payloads.append(payload)
        return {(item["en"], item["context"]): "期待" for item in payload}

    def fake_md_to_pdf(md_path):
        return os.path.join(paths.pdf_dir(), Path(md_path).stem + ".pdf")

    monkeypatch.setattr(dictation, "ask_json_with_retry", fake_retry)
    monkeypatch.setattr(dictation, "md_to_pdf", fake_md_to_pdf)

    md_path, pdf_path = asyncio.run(dictation.dictation_zh(str(source)))

    # 同一段落里重复的短语只请求一次翻译
    assert payloads == [[{"en": "look forward to", "context": content}]]
    assert Path(md_path) == Path(paths.md_dir()) / "story_dictation_zh.md"
    assert Path(pdf_path) == Path(paths.pdf_dir()) / "story_dictation_zh.pdf"
    assert Path(md_path).read_text(encoding="utf-8") == (
        "I **期待** 1._______  the trip and **期待** 2._______  it.")
    assert source.read_text(encoding="utf-8").startswith("I **look forward to**")


def test_dictation_zh_rejects_story_without_bold(workspace, tmp_path):
    source = tmp_path / "plain.md"
    _write_story(source, "no bold here")
    with pytest.raises(ValueError):
        asyncio.run(dictation.dictation_zh(str(source)))


def test_dictation_zh_raises_when_source_missing(tmp_path):
    with pytest.raises(FileNotFoundError):
        asyncio.run(dictation.dictation_zh(str(tmp_path / "missing.md")))


def test_dictation_zh_reuses_vocab_json_without_model_call(
        monkeypatch, workspace, tmp_path):
    source = tmp_path / "story.md"
    content = "We will **run** for president.\n\nShe helped **run** a newspaper."
    items = [
        {"en": "run", "zh": "竞选"},
        {"en": "run", "zh": "经营"},
    ]
    _write_story(source, content, items,
                 md_text=render.append_story_vocab_section(content, items))

    async def fail_retry(*args, **kwargs):
        raise AssertionError("已有匹配的词汇清单，不应再调用模型翻译")

    monkeypatch.setattr(dictation, "ask_json_with_retry", fail_retry)
    monkeypatch.setattr(dictation, "md_to_pdf",
                        lambda path: os.path.join(paths.pdf_dir(),
                                                  Path(path).stem + ".pdf"))

    md_path, _ = asyncio.run(dictation.dictation_zh(str(source)))

    out = Path(md_path).read_text(encoding="utf-8")
    assert "We will **竞选** 1.____  for president." in out
    assert "She helped **经营** 2.____  a newspaper." in out
    # 词汇表只存在于故事正文末尾，中文默写版不保留
    assert "词汇清单" not in out and "| 中文 |" not in out


def test_dictation_zh_falls_back_when_vocab_json_mismatched(
        monkeypatch, workspace, tmp_path):
    source = tmp_path / "story.md"
    content = "We will **run** for president.\n\nShe helped **run** a newspaper."
    _write_story(source, content, [{"en": "run", "zh": "错误的译文"}])
    payloads: list[list[dict[str, str]]] = []

    async def fake_retry(messages, expected, what, fields, max_attempts,
                         parse=None, expected_en=None, reasoning_effort="low"):
        payload = json.loads(messages[1]["content"])
        payloads.append(payload)
        return {(item["en"], item["context"]): "跑" for item in payload}

    monkeypatch.setattr(dictation, "ask_json_with_retry", fake_retry)
    monkeypatch.setattr(dictation, "md_to_pdf",
                        lambda path: os.path.join(paths.pdf_dir(),
                                                  Path(path).stem + ".pdf"))

    md_path, _ = asyncio.run(dictation.dictation_zh(str(source)))

    # 清单条数与加粗处数对不上，整体回退逐段翻译
    assert len(payloads) == 1 and len(payloads[0]) == 2
    out = Path(md_path).read_text(encoding="utf-8")
    assert "We will **跑** 1.____  for president." in out
    assert "She helped **跑** 2.____  a newspaper." in out
    assert "错误的译文" not in out


def test_dictation_all_generates_for_all_stories_and_skips_broken(
        monkeypatch, workspace):
    md_root = Path(paths.md_dir())
    bodies = {
        "story_1.md": "We will **run** for president.",
        "story_2.md": "She helped **run** a newspaper.",
    }
    for name, body in bodies.items():
        _write_story(md_root / name, body)
    broken = md_root / "story_0_old.md"
    broken.write_text("old story without json", encoding="utf-8")
    monkeypatch.setattr(
        dictation, "md_to_pdf",
        lambda path: os.path.join(paths.pdf_dir(), Path(path).stem + ".pdf"))

    results = asyncio.run(dictation.dictation_all())

    assert [Path(md).name for md, _ in results] == [
        "story_1_dictation.md", "story_2_dictation.md"]
    assert [Path(pdf).name for _, pdf in results] == [
        "story_1_dictation.pdf", "story_2_dictation.pdf"]
    for name in ("story_1_dictation.md", "story_2_dictation.md"):
        content = (md_root / name).read_text(encoding="utf-8")
        assert "1." in content and "__" in content
    # 生成出的默写版不会再被当成故事参与下一次批量生成
    assert [Path(path).name for path in io.find_story_mds()] == [
        "story_0_old.md", "story_1.md", "story_2.md"]


def test_dictation_all_returns_empty_without_stories(workspace):
    assert asyncio.run(dictation.dictation_all()) == []


def test_dictation_zh_all_generates_for_all_stories_and_skips_broken(
        monkeypatch, workspace):
    md_root = Path(paths.md_dir())
    _write_story(md_root / "story_1.md", "I **look forward to** the trip.")
    _write_story(md_root / "story_2.md", "We **take off** at noon.")
    _write_story(md_root / "story_3_plain.md", "no bold here")

    async def fake_retry(messages, expected, what, fields, max_attempts,
                         parse=None, expected_en=None, reasoning_effort="low"):
        payload = json.loads(messages[1]["content"])
        return {(item["en"], item["context"]): "期待" for item in payload}

    monkeypatch.setattr(dictation, "ask_json_with_retry", fake_retry)
    monkeypatch.setattr(
        dictation, "md_to_pdf",
        lambda path: os.path.join(paths.pdf_dir(), Path(path).stem + ".pdf"))

    results = asyncio.run(dictation.dictation_zh_all())

    assert [Path(md).name for md, _ in results] == [
        "story_1_dictation_zh.md", "story_2_dictation_zh.md"]
    out = (md_root / "story_1_dictation_zh.md").read_text(encoding="utf-8")
    assert "**期待** 1." in out
    out2 = (md_root / "story_2_dictation_zh.md").read_text(encoding="utf-8")
    assert "**期待** 1." in out2


def test_dictation_zh_all_returns_empty_without_stories(workspace):
    assert asyncio.run(dictation.dictation_zh_all()) == []
