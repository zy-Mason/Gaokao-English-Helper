# Copyright (C) 2026 Mason 朱懿
"""文件查找白盒：模拟工作目录未配置或目录已消失的边界。"""
import pytest

from src.infra import io, paths

pytestmark = pytest.mark.unit


def test_find_latest_md_returns_none_when_workspace_missing(monkeypatch, tmp_path):
    monkeypatch.setattr(paths, "_WORKSPACE", str(tmp_path / "missing"))
    assert io.find_latest_md() is None


def test_find_latest_md_returns_none_when_workspace_unset(monkeypatch):
    monkeypatch.setattr(paths, "_WORKSPACE", "")
    assert io.find_latest_md() is None


def test_find_story_mds_returns_empty_when_workspace_missing(monkeypatch, tmp_path):
    monkeypatch.setattr(paths, "_WORKSPACE", str(tmp_path / "missing"))
    assert io.find_story_mds() == []


def test_find_story_mds_returns_empty_when_workspace_unset(monkeypatch):
    monkeypatch.setattr(paths, "_WORKSPACE", "")
    assert io.find_story_mds() == []
