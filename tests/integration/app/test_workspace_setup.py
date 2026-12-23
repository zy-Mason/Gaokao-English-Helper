# Copyright (C) 2026 Mason 朱懿
"""工作目录设置的命令行流程：images 缺失时询问图片来源目录，并把其中的图片复制进工作目录 images。"""
import logging
import os
from pathlib import Path

import pytest

from src import main_cli
from src.infra import paths

pytestmark = pytest.mark.integration


def _feed_inputs(monkeypatch, answers: list[str]) -> list[str]:
    """让 input 依次返回给定回答，并记录每次显示的提示语。"""
    answers_iter = iter(answers)
    prompts: list[str] = []

    def fake_input(prompt: str = "") -> str:
        prompts.append(prompt)
        return next(answers_iter)

    monkeypatch.setattr("builtins.input", fake_input)
    return prompts


def test_ask_workspace_skips_source_when_images_exists(workspace, tmp_path, monkeypatch):
    root = tmp_path / "ws"
    (root / "images").mkdir(parents=True)
    prompts = _feed_inputs(monkeypatch, [str(root)])
    assert main_cli.ask_workspace() == os.path.abspath(str(root))
    assert len(prompts) == 1


def test_ask_workspace_copies_images_when_images_missing(workspace, tmp_path, monkeypatch):
    root = tmp_path / "ws"
    root.mkdir()
    source = tmp_path / "photos"
    source.mkdir()
    (source / "unit1.jpg").write_bytes(b"jpg")
    (source / "unit2.png").write_bytes(b"png")
    (source / "notes.txt").write_text("x", encoding="utf-8")
    prompts = _feed_inputs(monkeypatch, [str(root), str(source)])

    assert main_cli.ask_workspace() == os.path.abspath(str(root))

    assert len(prompts) == 2
    copied = sorted(path.name for path in Path(paths.images_dir()).iterdir())
    assert copied == ["unit1.jpg", "unit2.png"]
    assert (Path(paths.images_dir()) / "unit1.jpg").read_bytes() == b"jpg"
    # 是复制不是移动：原目录的照片仍在
    assert (source / "unit1.jpg").exists()


def test_ask_workspace_reprompts_invalid_source(workspace, tmp_path, monkeypatch, caplog):
    root = tmp_path / "ws"
    root.mkdir()
    empty = tmp_path / "empty"
    empty.mkdir()
    source = tmp_path / "photos"
    source.mkdir()
    (source / "a.jpg").write_bytes(b"a")
    prompts = _feed_inputs(monkeypatch, [
        str(root), str(tmp_path / "missing"), str(empty), str(source)])

    main_cli.ask_workspace()

    warnings = [record for record in caplog.records
                if record.levelno == logging.WARNING]
    assert len(warnings) == 2
    assert len(prompts) == 4
    assert (Path(paths.images_dir()) / "a.jpg").exists()


def test_ask_workspace_reprompts_missing_workspace_dir(workspace, tmp_path, monkeypatch, caplog):
    root = tmp_path / "ws"
    (root / "images").mkdir(parents=True)
    prompts = _feed_inputs(monkeypatch, ["", str(tmp_path / "missing"), str(root)])

    assert main_cli.ask_workspace() == os.path.abspath(str(root))
    levels = [record.levelno for record in caplog.records]
    assert logging.INFO in levels and logging.WARNING in levels
    assert len(prompts) == 3


def test_ask_workspace_rejects_images_file_and_reprompts(workspace, tmp_path, monkeypatch, caplog):
    bad = tmp_path / "bad"
    bad.mkdir()
    (bad / "images").write_text("x", encoding="utf-8")
    good = tmp_path / "good"
    (good / "images").mkdir(parents=True)
    prompts = _feed_inputs(monkeypatch, [str(bad), str(good)])

    assert main_cli.ask_workspace() == os.path.abspath(str(good))
    assert any(record.levelno == logging.WARNING for record in caplog.records)
    assert len(prompts) == 2


def test_ask_workspace_reprompts_source_when_copy_fails(workspace, tmp_path, monkeypatch, caplog):
    root = tmp_path / "ws"
    root.mkdir()
    source = tmp_path / "photos"
    source.mkdir()
    (source / "a.jpg").write_bytes(b"a")
    real_copy = main_cli.copy_images
    calls: list[int] = []

    def flaky_copy(source_dir: str, dest_dir: str) -> list[str]:
        calls.append(1)
        if len(calls) == 1:
            raise OSError("磁盘已满")
        return real_copy(source_dir, dest_dir)

    monkeypatch.setattr(main_cli, "copy_images", flaky_copy)
    prompts = _feed_inputs(monkeypatch, [str(root), str(source), str(source)])

    assert main_cli.ask_workspace() == os.path.abspath(str(root))
    assert any(record.levelno == logging.WARNING for record in caplog.records)
    assert len(prompts) == 3
    assert (Path(paths.images_dir()) / "a.jpg").exists()


def test_ask_workspace_copy_failure_keeps_old_workspace(workspace, tmp_path, monkeypatch):
    root = tmp_path / "ws"
    root.mkdir()
    source = tmp_path / "photos"
    source.mkdir()
    (source / "a.jpg").write_bytes(b"a")

    def fail_copy(source_dir: str, dest_dir: str) -> list[str]:
        raise OSError("磁盘已满")

    monkeypatch.setattr(main_cli, "copy_images", fail_copy)
    # 输入耗尽会以 StopIteration 结束循环，用它确认程序没有切到新工作目录
    _feed_inputs(monkeypatch, [str(root), str(source)])
    with pytest.raises(StopIteration):
        main_cli.ask_workspace()

    assert paths.workspace_dir() == workspace
    assert not (root / "images").exists()
