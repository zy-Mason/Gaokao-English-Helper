# Copyright (C) 2026 Mason 朱懿
"""路径与沙箱：同名避让、工作目录边界。"""
import os

import pytest

from src.infra import io, paths


def test_unique_path_appends_suffix(tmp_path):
    existing = tmp_path / "a.txt"
    existing.write_text("", encoding="utf-8")
    assert os.path.basename(io.unique_path(str(existing))) == "a_2.txt"


def test_is_in_workspace_distinguishes_inside_and_outside(workspace):
    assert paths.is_in_workspace(os.path.join(workspace, "x.txt"))
    assert not paths.is_in_workspace("/etc/passwd")


def test_ensure_in_workspace_rejects_outside_path(workspace):
    with pytest.raises(ValueError):
        paths.ensure_in_workspace("/etc/passwd", "测试路径")


def test_unique_path_returns_same_when_free(tmp_path):
    target = tmp_path / "new.txt"
    assert io.unique_path(str(target)) == str(target)


def test_unique_path_increments_until_free(tmp_path):
    for name in ("a.txt", "a_2.txt", "a_3.txt"):
        (tmp_path / name).write_text("", encoding="utf-8")
    found = io.unique_path(str(tmp_path / "a.txt"))
    assert os.path.basename(found) == "a_4.txt"


def test_prepare_workspace_creates_data_and_output(workspace, tmp_path):
    # 申请 workspace 夹具：它记下了旧工作目录，用例结束时会还原
    fresh = tmp_path / "fresh"
    (fresh / "images").mkdir(parents=True)
    result = paths.prepare_workspace(str(fresh))
    assert paths.workspace_dir() == result
    assert os.path.isdir(os.path.join(result, "data"))
    assert os.path.isdir(os.path.join(result, "output"))
