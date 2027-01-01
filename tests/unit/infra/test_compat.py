# Copyright (C) 2026 Mason 朱懿
"""旧版 images 素材目录搬迁合并（COMPAT-2.0(legacy-images-migration)）。"""
import logging
import os
from pathlib import Path

import pytest

from src.infra import compat, paths

pytestmark = pytest.mark.unit


def _legacy_root(tmp_path: Path) -> Path:
    """建一个只有旧版 images 目录的工作目录并返回其路径。"""
    root = tmp_path / "ws"
    (root / "images").mkdir(parents=True)
    return root


def test_migrate_moves_legacy_images_and_removes_old_dir(tmp_path):
    root = _legacy_root(tmp_path)
    (root / "images" / "a.jpg").write_bytes(b"a")
    (root / "images" / "b.txt").write_text("hello", encoding="utf-8")

    report = compat.migrate_legacy_images(str(root))

    assert report.moved == 2 and report.deduped == 0
    assert report.renamed == () and report.errors == ()
    assert report.removed_legacy is True
    assert not (root / "images").exists()
    source = root / "data" / "source"
    assert (source / "a.jpg").read_bytes() == b"a"
    assert (source / "b.txt").read_text(encoding="utf-8") == "hello"


def test_migrate_dedupes_identical_and_renames_conflicts(tmp_path, caplog):
    root = _legacy_root(tmp_path)
    source = root / "data" / "source"
    source.mkdir(parents=True)
    (source / "same.jpg").write_bytes(b"same")
    (source / "diff.jpg").write_bytes(b"new")
    (root / "images" / "same.jpg").write_bytes(b"same")
    (root / "images" / "diff.jpg").write_bytes(b"old")

    caplog.set_level(logging.INFO, logger="src.ui")
    report = compat.migrate_legacy_images(str(root))

    assert report.moved == 1 and report.deduped == 1
    assert report.removed_legacy is True
    assert (source / "same.jpg").read_bytes() == b"same"
    assert (source / "diff.jpg").read_bytes() == b"new"
    assert (source / "diff_legacy.jpg").read_bytes() == b"old"
    assert [os.path.basename(item) for item in report.renamed] == ["diff_legacy.jpg"]
    messages = [record.getMessage() for record in caplog.records]
    assert any("搬迁旧版 images" in message for message in messages)
    assert any("同名冲突" in message and "diff_legacy.jpg" in message
               for message in messages)


def test_migrate_renames_until_free_legacy_name(tmp_path):
    root = _legacy_root(tmp_path)
    source = root / "data" / "source"
    source.mkdir(parents=True)
    for name, content in (("a.jpg", b"new"), ("a_legacy.jpg", b"mid")):
        (source / name).write_bytes(content)
    (root / "images" / "a.jpg").write_bytes(b"old")

    report = compat.migrate_legacy_images(str(root))

    assert (source / "a_legacy_2.jpg").read_bytes() == b"old"
    assert [os.path.basename(item) for item in report.renamed] == ["a_legacy_2.jpg"]


def test_migrate_merges_subdirs_and_renames_type_conflicts(tmp_path):
    root = _legacy_root(tmp_path)
    source = root / "data" / "source"
    (source / "unit").mkdir(parents=True)
    (source / "unit" / "keep.jpg").write_bytes(b"new")
    (source / "book").write_bytes(b"file")
    (root / "images" / "unit").mkdir(parents=True)
    (root / "images" / "unit" / "keep.jpg").write_bytes(b"old")
    (root / "images" / "unit" / "extra.txt").write_text("x", encoding="utf-8")
    (root / "images" / "book").mkdir()
    (root / "images" / "book" / "p.txt").write_text("p", encoding="utf-8")

    report = compat.migrate_legacy_images(str(root))

    assert (source / "unit" / "keep.jpg").read_bytes() == b"new"
    assert (source / "unit" / "keep_legacy.jpg").read_bytes() == b"old"
    assert (source / "unit" / "extra.txt").read_text(encoding="utf-8") == "x"
    assert (source / "book_legacy" / "p.txt").read_text(encoding="utf-8") == "p"
    assert not (root / "images").exists()
    assert report.removed_legacy is True


def test_migrate_removes_empty_legacy_subdirs_without_creating_target(tmp_path):
    root = _legacy_root(tmp_path)
    (root / "images" / "empty").mkdir()
    (root / "images" / "empty" / "deeper").mkdir()

    report = compat.migrate_legacy_images(str(root))

    assert report.moved == 0 and report.errors == ()
    assert report.removed_legacy is True
    assert not (root / "data" / "source" / "empty").exists()
    assert not (root / "images").exists()


def test_migrate_is_noop_without_legacy_or_on_second_run(tmp_path):
    root = tmp_path / "ws"
    root.mkdir()
    assert compat.migrate_legacy_images(str(root)) == compat.MigrationReport()
    _legacy_root_path = root / "images"
    _legacy_root_path.mkdir()
    (_legacy_root_path / "a.jpg").write_bytes(b"a")
    first = compat.migrate_legacy_images(str(root))
    second = compat.migrate_legacy_images(str(root))
    assert first.moved == 1 and first.removed_legacy is True
    assert second == compat.MigrationReport()


def test_migrate_keeps_failed_file_and_legacy_dir(tmp_path, monkeypatch):
    root = _legacy_root(tmp_path)
    (root / "images" / "a.jpg").write_bytes(b"a")

    def fail_replace(src: str, dst: str) -> None:
        raise OSError("文件被占用")

    monkeypatch.setattr(compat.os, "replace", fail_replace)
    report = compat.migrate_legacy_images(str(root))

    assert report.moved == 0 and len(report.errors) == 1
    assert report.removed_legacy is False
    assert (root / "images" / "a.jpg").is_file()
    assert not (root / "data" / "source" / "a.jpg").exists()


def test_prepare_workspace_migrates_legacy_images_before_scanning(tmp_path, workspace):
    root = _legacy_root(tmp_path)
    (root / "images" / "a.jpg").write_bytes(b"a")
    result = paths.prepare_workspace(str(root))
    source = Path(result) / "data" / "source"
    assert result == os.path.abspath(str(root))
    assert source.is_dir()
    assert (source / "a.jpg").read_bytes() == b"a"
    assert not (root / "images").exists()
    assert paths.workspace_dir() == result
