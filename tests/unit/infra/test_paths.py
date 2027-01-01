# Copyright (C) 2026 Mason 朱懿
"""路径与工作目录边界：同名避让、边界校验与 fail-closed。"""
import os

import pytest

from src.infra import io, paths

pytestmark = pytest.mark.unit


def test_unique_path_appends_suffix(tmp_path):
    existing = tmp_path / "a.txt"
    existing.write_text("", encoding="utf-8")
    assert os.path.basename(io.unique_path(str(existing))) == "a_2.txt"


def test_ensure_in_workspace_rejects_outside_path(workspace):
    with pytest.raises(ValueError):
        paths.ensure_in_workspace("/etc/passwd", "测试路径")


def test_ensure_in_workspace_rejects_sibling_prefix(workspace, tmp_path):
    sibling = tmp_path.parent / f"{tmp_path.name}2"
    sibling.mkdir()
    with pytest.raises(ValueError):
        paths.ensure_in_workspace(str(sibling / "x.txt"), "测试路径")


def test_ensure_in_workspace_rejects_parent_traversal(workspace):
    target = os.path.join(workspace, "..", "outside.txt")
    with pytest.raises(ValueError):
        paths.ensure_in_workspace(target, "测试路径")


def test_unique_path_returns_same_when_free(tmp_path):
    target = tmp_path / "new.txt"
    assert io.unique_path(str(target)) == str(target)


def test_unique_path_increments_until_free(tmp_path):
    for name in ("a.txt", "a_2.txt", "a_3.txt"):
        (tmp_path / name).write_text("", encoding="utf-8")
    found = io.unique_path(str(tmp_path / "a.txt"))
    assert os.path.basename(found) == "a_4.txt"


def test_prepare_workspace_creates_all_subdirs(workspace, tmp_path):
    # 申请 workspace 夹具：它记下了旧工作目录，用例结束时会还原
    fresh = tmp_path / "fresh"
    fresh.mkdir()
    result = paths.prepare_workspace(str(fresh))
    assert paths.workspace_dir() == result
    assert os.path.isdir(paths.source_dir())
    assert os.path.isdir(os.path.join(result, "data"))
    assert paths.json_dir() == os.path.join(result, "data", "json")
    assert os.path.isdir(paths.json_dir())
    assert paths.story_json_dir() == os.path.join(result, "data", "stories")
    assert os.path.isdir(paths.story_json_dir())
    assert paths.log_dir() == os.path.join(result, "data", "logs")
    assert os.path.isdir(paths.log_dir())
    assert paths.md_dir() == os.path.join(result, "output", "md")
    assert paths.pdf_dir() == os.path.join(result, "output", "pdf")
    assert os.path.isdir(paths.md_dir())
    assert os.path.isdir(paths.pdf_dir())


def test_validate_workspace_rejects_missing_directory(tmp_path):
    with pytest.raises(NotADirectoryError):
        paths.validate_workspace(str(tmp_path / "missing"))


def test_validate_workspace_allows_missing_source_folder(tmp_path):
    root = tmp_path / "ws"
    root.mkdir()
    assert paths.validate_workspace(str(root)) == os.path.abspath(str(root))


def test_validate_workspace_rejects_source_as_file(tmp_path):
    root = tmp_path / "ws"
    root.mkdir()
    (root / "data").mkdir()
    (root / "data" / "source").write_text("x", encoding="utf-8")
    with pytest.raises(NotADirectoryError):
        paths.validate_workspace(str(root))


# COMPAT-2.0(legacy-images-migration): 旧版根目 images 同名文件仍被拒绝，2.0 移除
def test_validate_workspace_rejects_legacy_images_as_file(tmp_path):
    root = tmp_path / "ws"
    root.mkdir()
    (root / "images").write_text("x", encoding="utf-8")
    with pytest.raises(NotADirectoryError):
        paths.validate_workspace(str(root))


def test_validate_workspace_does_not_change_global_workspace(tmp_path):
    root = tmp_path / "valid"
    (root / "data" / "source").mkdir(parents=True)
    before = paths.workspace_dir()
    assert paths.validate_workspace(str(root)) == os.path.abspath(str(root))
    assert paths.workspace_dir() == before


def test_ensure_in_workspace_returns_absolute_path_for_inside_file(workspace):
    target = os.path.join(workspace, "sub", "new.md")
    assert paths.ensure_in_workspace(target, "md 路径") == os.path.abspath(target)


def test_item_json_path_uses_source_stem_in_json_dir(workspace):
    source = os.path.join(workspace, "data", "source", "unit1.txt")
    assert paths.item_json_path(source) == os.path.join(paths.json_dir(), "unit1.json")


def test_item_json_path_accepts_explicit_out_dir(workspace, tmp_path):
    assert paths.item_json_path("data/source/a.PNG", str(tmp_path)) == os.path.join(
        str(tmp_path), "a.json")


def test_assign_item_paths_increments_suffix_on_same_stem(tmp_path):
    sources = [str(tmp_path / "a.jpg"), str(tmp_path / "a.txt"), str(tmp_path / "a.md")]
    targets = paths.assign_item_paths(sources, str(tmp_path / "out"))
    assert [os.path.basename(targets[item]) for item in sources] == [
        "a.json", "a_2.json", "a_3.json"]


def test_story_json_path_uses_md_stem_in_stories_dir(workspace):
    md_path = os.path.join(paths.md_dir(), "story_20261224_143700.md")
    assert paths.story_json_path(md_path) == os.path.join(
        paths.story_json_dir(), "story_20261224_143700.json")


def test_story_json_path_accepts_explicit_out_dir(tmp_path):
    assert paths.story_json_path("output/md/story.md", str(tmp_path)) == os.path.join(
        str(tmp_path), "story.json")
