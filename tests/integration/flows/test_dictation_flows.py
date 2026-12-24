# Copyright (C) 2026 Mason 朱懿
"""默写版落盘链路：dictation 生成 _dictation.md、dictation_zh 按段落去重翻译后落盘并转 PDF。"""
import asyncio
import json
import os
from pathlib import Path

import pytest

from src.core import render
from src.flows import dictation
from src.infra import paths

pytestmark = pytest.mark.integration


def test_dictation_writes_new_md_with_blanks(workspace, tmp_path):
    source = tmp_path / "story.md"
    source.write_text("Before **look forward to** after.", encoding="utf-8")
    result = dictation.dictation(str(source))
    assert Path(result).parent == Path(paths.md_dir())
    assert os.path.basename(result) == "story_dictation.md"
    content = Path(result).read_text(encoding="utf-8")
    assert "1." in content and "__" in content
    # 原故事文件保持不变，默写版另存为新文件
    assert source.read_text(encoding="utf-8") == "Before **look forward to** after."


def test_dictation_raises_when_source_missing(tmp_path):
    with pytest.raises(FileNotFoundError):
        dictation.dictation(str(tmp_path / "missing.md"))


def test_dictation_removes_appended_vocab_section(workspace, tmp_path):
    body = "Before **look forward to** after."
    table = render.append_story_vocab_section(
        body, [{"en": "look forward to", "zh": "期待"}])
    source = tmp_path / "story.md"
    source.write_text(table, encoding="utf-8")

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
    source.write_text(content, encoding="utf-8")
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


def test_dictation_zh_rejects_md_without_bold(tmp_path):
    source = tmp_path / "plain.md"
    source.write_text("no bold here", encoding="utf-8")
    with pytest.raises(ValueError):
        asyncio.run(dictation.dictation_zh(str(source)))


def test_dictation_zh_raises_when_source_missing(tmp_path):
    with pytest.raises(FileNotFoundError):
        asyncio.run(dictation.dictation_zh(str(tmp_path / "missing.md")))


def test_dictation_zh_reuses_vocab_json_without_model_call(
        monkeypatch, workspace, tmp_path):
    source = tmp_path / "story.md"
    content = "We will **run** for president.\n\nShe helped **run** a newspaper."
    source.write_text(render.append_story_vocab_section(content, [
        {"en": "run", "zh": "竞选"},
        {"en": "run", "zh": "经营"},
    ]), encoding="utf-8")
    Path(paths.vocab_json_path(str(source))).write_text(json.dumps({"items": [
        {"en": "run", "zh": "竞选"},
        {"en": "run", "zh": "经营"},
    ]}, ensure_ascii=False), encoding="utf-8")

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
    source.write_text(content, encoding="utf-8")
    Path(paths.vocab_json_path(str(source))).write_text(json.dumps({"items": [
        {"en": "run", "zh": "错误的译文"},
    ]}, ensure_ascii=False), encoding="utf-8")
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
