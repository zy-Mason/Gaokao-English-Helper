# Copyright (C) 2026 Mason 朱懿
"""默写版落盘链路：dictation 生成 _dictation.md、dictation_zh 按段落去重翻译后落盘并转 PDF。"""
import asyncio
import json
import os
from pathlib import Path

import pytest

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
