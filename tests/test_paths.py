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
