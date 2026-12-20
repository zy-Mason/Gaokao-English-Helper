# Copyright (C) 2026 Mason 朱懿
"""md → pdf 落盘位置：pdf 固定写到 output/pdf，批量转换跳过已存在的 pdf。"""
import logging
import sys
import types
from pathlib import Path

import pytest

from src.infra import io, paths, pdf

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


def test_md_to_pdf_appends_extra_style_sheet(monkeypatch, workspace):
    captured: dict[str, str] = {}
    module = types.ModuleType("pdfpecker")

    def markdown_file_to_pdf(md_path: str, pdf_path: str, **kwargs: str) -> None:
        captured.update(kwargs)
        Path(pdf_path).write_bytes(b"%PDF")

    module.markdown_file_to_pdf = markdown_file_to_pdf  # type: ignore[attr-defined]
    monkeypatch.setitem(sys.modules, "pdfpecker", module)
    source = Path(paths.md_dir()) / "writing.md"
    source.write_text("# hi", encoding="utf-8")

    pdf.md_to_pdf(str(source), ".writing { color: red; }")

    assert "Microsoft YaHei" in captured["user_style_sheet"]
    assert ".writing { color: red; }" in captured["user_style_sheet"]


def test_md_to_pdf_auto_applies_writing_style_for_writing_sheet(monkeypatch, workspace):
    styles: dict[str, str] = {}
    module = types.ModuleType("pdfpecker")

    def markdown_file_to_pdf(md_path: str, pdf_path: str, **kwargs: object) -> None:
        styles[Path(md_path).name] = str(kwargs.get("user_style_sheet", ""))
        Path(pdf_path).write_bytes(b"%PDF")

    module.markdown_file_to_pdf = markdown_file_to_pdf  # type: ignore[attr-defined]
    monkeypatch.setitem(sys.modules, "pdfpecker", module)
    writing = Path(paths.md_dir()) / "writing_20261219_120000.md"
    story = Path(paths.md_dir()) / "story_1.md"
    writing.write_text("# hi", encoding="utf-8")
    story.write_text("# hi", encoding="utf-8")

    pdf.md_to_pdf(str(writing))
    pdf.md_to_pdf(str(story))

    assert pdf.WRITING_STYLE_SHEET in styles[writing.name]
    assert pdf.WRITING_STYLE_SHEET not in styles[story.name]


def test_md_dir_to_pdf_keeps_writing_style_for_writing_sheet(monkeypatch, workspace):
    styles: dict[str, str] = {}
    module = types.ModuleType("pdfpecker")

    def markdown_file_to_pdf(md_path: str, pdf_path: str, **kwargs: object) -> None:
        styles[Path(md_path).name] = str(kwargs.get("user_style_sheet", ""))
        Path(pdf_path).write_bytes(b"%PDF")

    module.markdown_file_to_pdf = markdown_file_to_pdf  # type: ignore[attr-defined]
    monkeypatch.setitem(sys.modules, "pdfpecker", module)
    md_root = Path(paths.md_dir())
    writing = md_root / "writing_20261219_120000.md"
    story = md_root / "story_1.md"
    writing.write_text("# hi", encoding="utf-8")
    story.write_text("# hi", encoding="utf-8")

    converted, skipped = pdf.md_dir_to_pdf()

    assert [Path(path).name for path in converted] == ["story_1.pdf", "writing_20261219_120000.pdf"]
    assert skipped == []
    assert pdf.WRITING_STYLE_SHEET in styles[writing.name]
    assert pdf.WRITING_STYLE_SHEET not in styles[story.name]


def test_md_dir_to_pdf_returns_empty_when_md_dir_missing(monkeypatch, tmp_path):
    monkeypatch.setattr(paths, "_WORKSPACE", str(tmp_path / "gone"))
    assert pdf.md_dir_to_pdf() == ([], [])


def test_md_dir_to_single_pdf_merges_sorted_and_converts(monkeypatch, workspace):
    calls = _fake_pdfpecker(monkeypatch)
    md_root = Path(paths.md_dir())
    (md_root / "b.md").write_text("# B\n\nbbb", encoding="utf-8")
    (md_root / "a.md").write_text("# A\n\naaa", encoding="utf-8")
    (md_root / "merged_20260101_000000.md").write_text("# old merge", encoding="utf-8")
    (md_root / "notes.txt").write_text("x", encoding="utf-8")

    result = pdf.md_dir_to_single_pdf()

    assert result is not None
    merged_md, merged_pdf = result
    assert Path(merged_md).parent == md_root
    assert Path(merged_md).name.startswith(io.MERGED_MD_PREFIX)
    assert Path(merged_md).read_text(encoding="utf-8") == (
        "# A\n\naaa\n\n---\n\n# B\n\nbbb\n")
    assert "old merge" not in Path(merged_md).read_text(encoding="utf-8")
    assert Path(merged_pdf) == Path(paths.pdf_dir()) / (
        Path(merged_md).stem + ".pdf")
    assert Path(merged_pdf).read_bytes() == b"%PDF"
    assert calls == [(merged_md, merged_pdf)]


def test_md_dir_to_single_pdf_does_not_overwrite_previous_merge(monkeypatch, workspace):
    _fake_pdfpecker(monkeypatch)
    md_root = Path(paths.md_dir())
    (md_root / "a.md").write_text("# A", encoding="utf-8")

    first = pdf.md_dir_to_single_pdf()
    second = pdf.md_dir_to_single_pdf()

    assert first is not None and second is not None
    assert first[0] != second[0]
    assert Path(first[0]).is_file() and Path(second[0]).is_file()
    # 第二次合并跳过第一次的 merged_ 产物，不会把旧合并结果再拼进去
    assert Path(second[0]).read_text(encoding="utf-8") == "# A\n"


def test_md_dir_to_single_pdf_returns_none_without_md(monkeypatch, workspace):
    assert pdf.md_dir_to_single_pdf() is None
    (Path(paths.md_dir()) / "empty.md").write_text("  \n", encoding="utf-8")
    assert pdf.md_dir_to_single_pdf() is None


def test_md_dir_to_single_pdf_returns_none_when_md_dir_missing(monkeypatch, tmp_path):
    monkeypatch.setattr(paths, "_WORKSPACE", str(tmp_path / "gone"))
    assert pdf.md_dir_to_single_pdf() is None
