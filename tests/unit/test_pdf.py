# Copyright (C) 2026 Mason 朱懿
"""md → pdf 落盘位置：pdf 固定写到 output/pdf，批量转换跳过已存在的 pdf。"""
import logging
import sys
import types
from pathlib import Path

import pytest

from src.infra import paths, pdf

pytestmark = pytest.mark.unit


def _fake_pdfpecker(monkeypatch):
    """注入假的 pdfpecker，记录调用并写出占位 pdf；不依赖真实第三方库。"""
    calls: list[tuple[str, str]] = []
    module = types.ModuleType("pdfpecker")

    def markdown_file_to_pdf(md_path: str, pdf_path: str, **kwargs: object) -> None:
        calls.append((md_path, pdf_path))
        Path(pdf_path).write_bytes(b"%PDF")

    module.markdown_file_to_pdf = markdown_file_to_pdf  # type: ignore[attr-defined]
    monkeypatch.setitem(sys.modules, "pdfpecker", module)
    return calls


def test_md_to_pdf_writes_into_pdf_dir_with_same_stem(monkeypatch, workspace):
    calls = _fake_pdfpecker(monkeypatch)
    source = Path(paths.md_dir()) / "story.md"
    source.write_text("# hi", encoding="utf-8")

    result = pdf.md_to_pdf(str(source))

    assert Path(result) == Path(paths.pdf_dir()) / "story.pdf"
    assert Path(result).read_bytes() == b"%PDF"
    assert calls == [(str(source), str(Path(paths.pdf_dir()) / "story.pdf"))]


def test_md_dir_to_pdf_converts_missing_and_skips_existing(monkeypatch, workspace, caplog):
    caplog.set_level(logging.INFO, logger="src.infra.pdf")
    calls = _fake_pdfpecker(monkeypatch)
    md_root = Path(paths.md_dir())
    (md_root / "a.md").write_text("a", encoding="utf-8")
    (md_root / "b.md").write_text("b", encoding="utf-8")
    (md_root / "notes.txt").write_text("x", encoding="utf-8")
    existing = Path(paths.pdf_dir()) / "a.pdf"
    existing.write_bytes(b"old")

    converted, skipped = pdf.md_dir_to_pdf()

    assert [Path(path).name for path in converted] == ["b.pdf"]
    assert [Path(path).name for path in skipped] == ["a.pdf"]
    assert existing.read_bytes() == b"old"
    assert [Path(path).name for path, _ in calls] == ["b.md"]

    converted, skipped = pdf.md_dir_to_pdf()
    assert converted == []
    assert [Path(path).name for path in skipped] == ["a.pdf", "b.pdf"]
    assert "批量转换 PDF 完成：新生成 0 篇，跳过 2 篇" in caplog.text


def test_md_dir_to_pdf_returns_empty_when_md_dir_missing(monkeypatch, tmp_path):
    monkeypatch.setattr(paths, "_WORKSPACE", str(tmp_path / "gone"))
    assert pdf.md_dir_to_pdf() == ([], [])
