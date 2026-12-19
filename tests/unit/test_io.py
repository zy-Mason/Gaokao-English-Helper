# Copyright (C) 2026 Mason 朱懿
"""文件查找与底层读写：最近修改的 md、get_file_object、find_images。"""
import os
from pathlib import Path

import pytest

from src.infra import io, paths

pytestmark = pytest.mark.unit


def test_find_latest_md_picks_newest_and_skips_dictation(workspace):
    old = Path(workspace) / "old.md"
    new = Path(workspace) / "new.md"
    dictation = Path(workspace) / "x_dictation.md"
    for path, mtime in ((old, 1), (new, 2), (dictation, 3)):
        path.write_text("", encoding="utf-8")
        os.utime(path, (mtime, mtime))
    assert os.path.basename(io.find_latest_md()) == "new.md"


def test_find_latest_md_returns_none_when_no_md(workspace):
    assert io.find_latest_md() is None


def test_find_latest_md_can_include_dictation(workspace):
    old = Path(workspace) / "old.md"
    new = Path(workspace) / "x_dictation.md"
    for path, mtime in ((old, 1), (new, 2)):
        path.write_text("", encoding="utf-8")
        os.utime(path, (mtime, mtime))
    assert os.path.basename(io.find_latest_md(exclude_dictation=False)) == "x_dictation.md"


def test_get_file_object_creates_missing_dirs_and_appends(tmp_path):
    target = tmp_path / "nested" / "dir" / "log.txt"
    with io.get_file_object(str(target)) as handle:
        handle.write("first")
    with io.get_file_object(str(target)) as handle:
        handle.write("-second")
    assert target.read_text(encoding="utf-8") == "first-second"


def test_find_images_keeps_whitelisted_suffix_only(tmp_path):
    (tmp_path / "a.jpg").write_text("", encoding="utf-8")
    (tmp_path / "b.PNG").write_text("", encoding="utf-8")
    (tmp_path / "c.txt").write_text("", encoding="utf-8")
    (tmp_path / "sub").mkdir()
    found = {os.path.basename(path) for path in io.find_images(str(tmp_path))}
    assert found == {"a.jpg", "b.PNG"}
    with pytest.raises(NotADirectoryError):
        io.find_images(str(tmp_path / "missing"))


def test_find_latest_md_ignores_non_md_files(workspace):
    (Path(workspace) / "notes.txt").write_text("x", encoding="utf-8")
    assert io.find_latest_md() is None
    md = Path(workspace) / "story.md"
    md.write_text("", encoding="utf-8")
    assert io.find_latest_md() == str(md)


def test_find_latest_md_returns_none_when_workspace_missing(monkeypatch, tmp_path):
    monkeypatch.setattr(paths, "_WORKSPACE", str(tmp_path / "missing"))
    assert io.find_latest_md() is None
