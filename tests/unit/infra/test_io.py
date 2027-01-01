# Copyright (C) 2026 Mason 朱懿
"""文件查找与底层读写：最近修改的 md、get_file_object、find_images。"""
import os
from pathlib import Path

import pytest

from src.infra import io, paths

pytestmark = pytest.mark.unit


def test_find_latest_md_picks_newest_and_skips_dictation(workspace):
    md_root = Path(paths.md_dir())
    old = md_root / "old.md"
    new = md_root / "new.md"
    dictation = md_root / "x_dictation.md"
    for path, mtime in ((old, 1), (new, 2), (dictation, 3)):
        path.write_text("", encoding="utf-8")
        os.utime(path, (mtime, mtime))
    assert os.path.basename(io.find_latest_md()) == "new.md"


def test_find_latest_md_skips_writing_sheet(workspace):
    md_root = Path(paths.md_dir())
    story = md_root / "story_1.md"
    writing = md_root / "writing_20261219_120000.md"
    for path, mtime in ((story, 1), (writing, 2)):
        path.write_text("", encoding="utf-8")
        os.utime(path, (mtime, mtime))
    assert os.path.basename(io.find_latest_md()) == "story_1.md"


def test_find_latest_md_skips_merged_sheet(workspace):
    md_root = Path(paths.md_dir())
    story = md_root / "story_1.md"
    merged = md_root / "merged_20261219_120000.md"
    for path, mtime in ((story, 1), (merged, 2)):
        path.write_text("", encoding="utf-8")
        os.utime(path, (mtime, mtime))
    assert os.path.basename(io.find_latest_md()) == "story_1.md"


def test_find_latest_md_returns_none_when_no_md(workspace):
    assert io.find_latest_md() is None


def test_find_latest_md_can_include_dictation(workspace):
    md_root = Path(paths.md_dir())
    old = md_root / "old.md"
    new = md_root / "x_dictation.md"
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


def test_find_texts_keeps_txt_md_only(tmp_path):
    (tmp_path / "a.txt").write_text("x", encoding="utf-8")
    (tmp_path / "b.MD").write_text("y", encoding="utf-8")
    (tmp_path / "c.jpg").write_bytes(b"img")
    (tmp_path / "d.json").write_text("{}", encoding="utf-8")
    (tmp_path / "sub").mkdir()
    assert [os.path.basename(path) for path in io.find_texts(str(tmp_path))] == [
        "a.txt", "b.MD"]
    with pytest.raises(NotADirectoryError):
        io.find_texts(str(tmp_path / "missing"))


def test_find_sources_returns_images_and_texts_sorted(tmp_path):
    for name in ("b.txt", "a.jpg", "c.md", "ignore.docx"):
        (tmp_path / name).write_bytes(b"x")
    assert [os.path.basename(path) for path in io.find_sources(str(tmp_path))] == [
        "a.jpg", "b.txt", "c.md"]


def test_read_text_file_handles_bom_encodings_and_newlines(tmp_path):
    utf8_bom = tmp_path / "bom.txt"
    utf8_bom.write_bytes(b"\xef\xbb\xbfhello\r\nworld")
    assert io.read_text_file(str(utf8_bom)) == "hello\nworld"

    gb = tmp_path / "gb.txt"
    gb.write_bytes("中文释义".encode("gb18030"))
    assert io.read_text_file(str(gb)) == "中文释义"

    utf16 = tmp_path / "u16.txt"
    utf16.write_bytes("你好\r世界".encode("utf-16"))
    assert io.read_text_file(str(utf16)) == "你好\n世界"

    empty = tmp_path / "empty.txt"
    empty.write_bytes(b"")
    assert io.read_text_file(str(empty)) == ""


def test_read_text_file_rejects_undecodable_bytes(tmp_path):
    bad = tmp_path / "bad.txt"
    bad.write_bytes(b"\xff\xff\xff\xff")
    with pytest.raises(ValueError) as excinfo:
        io.read_text_file(str(bad))
    assert "无法识别文本编码" in str(excinfo.value)


def test_copy_sources_copies_images_and_texts_and_creates_dest(tmp_path):
    source = tmp_path / "src"
    source.mkdir()
    (source / "a.jpg").write_bytes(b"img")
    (source / "b.PNG").write_bytes(b"img2")
    (source / "c.txt").write_text("x", encoding="utf-8")
    (source / "d.md").write_text("y", encoding="utf-8")
    (source / "ignore.pdf").write_bytes(b"pdf")
    (source / "sub").mkdir()
    dest = tmp_path / "dest"
    copied = io.copy_sources(str(source), str(dest))
    assert sorted(os.path.basename(path) for path in copied) == [
        "a.jpg", "b.PNG", "c.txt", "d.md"]
    assert sorted(path.name for path in dest.iterdir()) == [
        "a.jpg", "b.PNG", "c.txt", "d.md"]
    assert (dest / "a.jpg").read_bytes() == b"img"
    assert (dest / "c.txt").read_text(encoding="utf-8") == "x"


# COMPAT-2.0(legacy-headless-image-source): include_text=False 只复制图片，2.0 移除
def test_copy_sources_can_copy_images_only_for_legacy_source(tmp_path):
    source = tmp_path / "src"
    source.mkdir()
    (source / "a.jpg").write_bytes(b"img")
    (source / "c.txt").write_text("x", encoding="utf-8")
    dest = tmp_path / "dest"
    copied = io.copy_sources(str(source), str(dest), include_text=False)
    assert [os.path.basename(path) for path in copied] == ["a.jpg"]
    assert [path.name for path in dest.iterdir()] == ["a.jpg"]


def test_copy_sources_rejects_missing_source(tmp_path):
    with pytest.raises(NotADirectoryError):
        io.copy_sources(str(tmp_path / "missing"), str(tmp_path / "dest"))


def test_copy_sources_failure_leaves_no_partial_dest(tmp_path, monkeypatch):
    source = tmp_path / "src"
    source.mkdir()
    (source / "a.jpg").write_bytes(b"1")
    (source / "b.txt").write_text("2", encoding="utf-8")
    real_copy2 = io.shutil.copy2
    calls: list[str] = []

    def flaky_copy2(src: str, dst: str) -> object:
        calls.append(src)
        if len(calls) == 2:
            raise OSError("磁盘已满")
        return real_copy2(src, dst)

    monkeypatch.setattr(io.shutil, "copy2", flaky_copy2)
    dest = tmp_path / "dest"
    with pytest.raises(OSError):
        io.copy_sources(str(source), str(dest))
    # 失败时目标目录不出现，临时目录也清理干净
    assert not dest.exists()
    assert [path.name for path in tmp_path.iterdir()] == ["src"]


def test_copy_sources_merges_into_existing_dest(tmp_path):
    source = tmp_path / "src"
    source.mkdir()
    (source / "a.jpg").write_bytes(b"new")
    (source / "b.txt").write_text("new", encoding="utf-8")
    (source / "c.png").write_bytes(b"b")
    dest = tmp_path / "dest"
    dest.mkdir()
    (dest / "a.jpg").write_bytes(b"old")
    (dest / "b.txt").write_text("old", encoding="utf-8")
    (dest / "keep.json").write_text("k", encoding="utf-8")

    io.copy_sources(str(source), str(dest))

    assert (dest / "a.jpg").read_bytes() == b"new"
    assert (dest / "b.txt").read_text(encoding="utf-8") == "new"
    assert (dest / "c.png").read_bytes() == b"b"
    assert (dest / "keep.json").read_text(encoding="utf-8") == "k"
    assert not any(path.name.startswith(".copy_sources_") for path in tmp_path.iterdir())


def test_find_json_files_returns_sorted_json_only(tmp_path):
    (tmp_path / "b.json").write_text("", encoding="utf-8")
    (tmp_path / "a.JSON").write_text("", encoding="utf-8")
    (tmp_path / "c.txt").write_text("", encoding="utf-8")
    (tmp_path / "sub").mkdir()
    assert [os.path.basename(path) for path in io.find_json_files(str(tmp_path))] == [
        "a.JSON", "b.json"]


def test_find_json_files_returns_empty_when_dir_missing(tmp_path):
    assert io.find_json_files(str(tmp_path / "missing")) == []


def test_find_latest_md_ignores_non_md_files(workspace):
    md_root = Path(paths.md_dir())
    (md_root / "notes.txt").write_text("x", encoding="utf-8")
    assert io.find_latest_md() is None
    md = md_root / "story.md"
    md.write_text("", encoding="utf-8")
    assert io.find_latest_md() == str(md)


def test_find_latest_md_only_scans_md_dir(workspace):
    # 工作目录其它位置（如根目录）的 md 不算产物，不被选中
    outside = Path(workspace) / "loose.md"
    outside.write_text("", encoding="utf-8")
    assert io.find_latest_md() is None


def test_find_story_mds_returns_all_stories_sorted_and_skips_derived(workspace):
    md_root = Path(paths.md_dir())
    for name in ("story_b.md", "story_a.md", "story_a_dictation.md",
                 "story_a_dictation_zh.md", "writing_20260101_000000.md",
                 "merged_20260101_000000.md", "notes.txt"):
        (md_root / name).write_text("", encoding="utf-8")
    (md_root / "folder.md").mkdir()
    assert [os.path.basename(path) for path in io.find_story_mds()] == [
        "story_a.md", "story_b.md"]


def test_find_story_mds_returns_empty_when_md_dir_missing(workspace):
    os.rmdir(paths.md_dir())
    assert io.find_story_mds() == []
