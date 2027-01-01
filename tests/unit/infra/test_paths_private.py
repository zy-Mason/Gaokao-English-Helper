# Copyright (C) 2026 Mason 朱懿
"""路径校验白盒：工作目录尚未配置时的失败行为与空根目录判定。"""
import pytest

from src.infra import paths

pytestmark = pytest.mark.unit


def test_ensure_in_workspace_rejects_when_workspace_unset(monkeypatch):
    monkeypatch.setattr(paths, "_WORKSPACE", "")
    with pytest.raises(ValueError) as excinfo:
        paths.ensure_in_workspace("/tmp/anywhere.txt", "测试路径")
    assert "尚未设置工作目录" in str(excinfo.value)


def test_is_within_false_for_empty_root():
    assert not paths._is_within("/tmp/anywhere.txt", "")
