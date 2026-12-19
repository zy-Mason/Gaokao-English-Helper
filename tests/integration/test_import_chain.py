# Copyright (C) 2026 Mason 朱懿
"""导入链：全部业务模块与两个入口可导入，且不把 pdfpecker 拖进 sys.modules。"""
import importlib
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]

pytestmark = pytest.mark.integration


def test_all_business_modules_imported(modules):
    expected = sum(
        1
        for package in ("infra", "core", "llm", "flows")
        for path in (ROOT / "src" / package).glob("*.py")
        if path.stem != "__init__"
    )
    assert len(modules) == expected


def test_both_entries_importable():
    for name in ("src.main_cli", "src.main_web"):
        assert importlib.import_module(name) is not None


def test_pdfpecker_not_loaded_after_imports(modules):
    assert "pdfpecker" not in sys.modules, "pdfpecker 应在 md_to_pdf 内懒加载"
