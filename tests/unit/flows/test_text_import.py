# Copyright (C) 2026 Mason 朱懿
"""文本导入链：分块边界、自定义上限、单文件全部成功或整体失败与去重。"""
import asyncio

import pytest

from src.core import schema
from src.flows import ocr, text_import

pytestmark = pytest.mark.unit


def test_split_chunks_returns_empty_for_blank_text():
    assert text_import.split_chunks("") == []
    assert text_import.split_chunks(" \n\n\t ") == []


def test_split_chunks_rejects_non_positive_limit():
    with pytest.raises(ValueError):
        text_import.split_chunks("hello", limit=0)


def test_split_chunks_merges_blocks_within_limit_and_prefers_headings():
    text = "# Unit 1\n\napple 苹果\n\n# Unit 2\n\nbanana 香蕉"
    chunks = text_import.split_chunks(text, limit=100)
    assert chunks == ["# Unit 1\n\napple 苹果", "# Unit 2\n\nbanana 香蕉"]


def test_split_chunks_splits_oversized_block_by_lines_and_spaces():
    lines = "\n".join(f"line{i} word 释义" for i in range(30))
    chunks = text_import.split_chunks(lines, limit=40)
    assert len(chunks) > 1
    assert all(0 < len(chunk) <= 40 for chunk in chunks)
    assert all(chunk.strip() for chunk in chunks)

    long_word = "a" * 100
    hard = text_import.split_chunks(long_word, limit=30)
    assert all(len(chunk) <= 30 for chunk in hard)
    assert "".join(hard) == long_word


def test_process_text_file_empty_returns_empty(tmp_path):
    path = tmp_path / "empty.txt"
    path.write_text("  \n\n ", encoding="utf-8")
    assert asyncio.run(text_import.process_text_file(str(path))) == []


def test_process_text_file_merges_chunks_and_dedupes(monkeypatch, tmp_path):
    path = tmp_path / "note.txt"
    # 超过默认分块上限，确保产生多块
    path.write_text("apple 苹果\n\n" * 400, encoding="utf-8")
    calls: list[str] = []

    async def fake_aijsoner(chunk: str) -> list[schema.WordItem]:
        calls.append(chunk)
        return [schema.new_item("apple", "苹果"), schema.new_item("banana", "香蕉")]

    monkeypatch.setattr(text_import, "aijsoner", fake_aijsoner)
    items = asyncio.run(text_import.process_text_file(str(path)))

    assert len(calls) > 1
    assert [(item["en"], item["zh"]) for item in items] == [
        ("apple", "苹果"), ("banana", "香蕉")]
    assert all(item["score"] is None and item["tag"] is None for item in items)


def test_process_text_file_failure_reports_chunk_and_raises(monkeypatch, tmp_path):
    path = tmp_path / "broken.md"
    path.write_text("# Title\n\nhello", encoding="utf-8")

    async def fail_aijsoner(chunk: str) -> list[schema.WordItem]:
        raise RuntimeError("模型超时")

    monkeypatch.setattr(text_import, "aijsoner", fail_aijsoner)
    with pytest.raises(RuntimeError) as excinfo:
        asyncio.run(text_import.process_text_file(str(path)))
    message = str(excinfo.value)
    assert "broken.md" in message and "第 1/1 块整理失败" in message
    assert "模型超时" in message


def test_text_import_reuses_ocr_aijsoner():
    assert text_import.aijsoner is ocr.aijsoner
