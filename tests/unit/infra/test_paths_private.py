# Copyright (C) 2026 Mason 朱懿
"""路径沙箱白盒：工作目录尚未配置时的边界判定。"""
import pytest

from src.infra import paths

pytestmark = pytest.mark.unit


def test_is_in_workspace_true_before_workspace_configured(monkeypatch):
    monkeypatch.setattr(paths, "_WORKSPACE", "")
    assert paths.is_in_workspace("/tmp/anywhere.txt")
