# Copyright (C) 2026 Mason 朱懿
"""PDF 批量转换白盒：模拟输出目录不存在时的空结果分支。"""
import pytest

from src.infra import paths, pdf

pytestmark = pytest.mark.unit


def test_md_dir_to_pdf_returns_empty_when_md_dir_missing(monkeypatch, tmp_path):
    monkeypatch.setattr(paths, "_WORKSPACE", str(tmp_path / "gone"))
    assert pdf.md_dir_to_pdf() == ([], [])


def test_md_dir_to_single_pdf_returns_none_when_md_dir_missing(monkeypatch, tmp_path):
    monkeypatch.setattr(paths, "_WORKSPACE", str(tmp_path / "gone"))
    assert pdf.md_dir_to_single_pdf() is None
