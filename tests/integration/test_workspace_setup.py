# Copyright (C) 2026 Mason 朱懿
"""工作目录设置：images 缺失时询问图片来源目录，并把其中的图片复制进工作目录 images。"""
import asyncio
import os
import types
from pathlib import Path

import pytest

from src import main_cli
from src.infra import paths
from src.infra.config import ConfigCheckResult, Settings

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


def test_ask_workspace_reprompts_invalid_source(workspace, tmp_path, monkeypatch, capsys):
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

    out = capsys.readouterr().out
    assert "目录不存在" in out
    assert "该目录下没有图片" in out
    assert len(prompts) == 4
    assert (Path(paths.images_dir()) / "a.jpg").exists()


def test_ask_workspace_reprompts_missing_workspace_dir(workspace, tmp_path, monkeypatch, capsys):
    root = tmp_path / "ws"
    (root / "images").mkdir(parents=True)
    prompts = _feed_inputs(monkeypatch, ["", str(tmp_path / "missing"), str(root)])

    assert main_cli.ask_workspace() == os.path.abspath(str(root))
    out = capsys.readouterr().out
    assert "工作目录不能为空" in out
    assert "目录不存在" in out
    assert len(prompts) == 3


def test_ask_workspace_rejects_images_file_and_reprompts(workspace, tmp_path, monkeypatch, capsys):
    bad = tmp_path / "bad"
    bad.mkdir()
    (bad / "images").write_text("x", encoding="utf-8")
    good = tmp_path / "good"
    (good / "images").mkdir(parents=True)
    prompts = _feed_inputs(monkeypatch, [str(bad), str(good)])

    assert main_cli.ask_workspace() == os.path.abspath(str(good))
    out = capsys.readouterr().out
    assert "images 不是文件夹" in out
    assert len(prompts) == 2


def test_ask_workspace_reprompts_source_when_copy_fails(workspace, tmp_path, monkeypatch, capsys):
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
    out = capsys.readouterr().out
    assert "复制图片失败" in out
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


def _ok_result() -> ConfigCheckResult:
    """一份校验通过的假配置结果，避免 Web 流程测试真的去联网校验 Key。"""
    return ConfigCheckResult(
        ok=True,
        settings=Settings(path=None, api_key="sk-test",
                          base_url="https://example.com/", model="m"),
        error="", config_path=None, created_template=None)


def _make_web_ui(notifications: list[tuple[str, str]]) -> tuple[object, list[bool]]:
    """不构建页面的 WebUI 实例：只带上 _validate_candidate 需要的字段与打桩方法。"""
    from src import main_web

    ui_obj = main_web.WebUI.__new__(main_web.WebUI)
    ui_obj._validating = False
    ui_obj._fail_dialog = None
    ui_obj.source_input = types.SimpleNamespace(value="")
    busy: list[bool] = []
    ui_obj._set_form_busy = busy.append
    ui_obj.refresh_status = lambda: None
    ui_obj._notify = lambda message, kind="info": notifications.append((kind, message))
    return ui_obj, busy


def test_web_copy_failure_keeps_workspace_and_releases_busy(
        workspace, tmp_path, monkeypatch):
    from src import main_web

    root = tmp_path / "ws"
    root.mkdir()
    source = tmp_path / "photos"
    source.mkdir()
    (source / "a.jpg").write_bytes(b"a")
    notifications: list[tuple[str, str]] = []
    ui_obj, busy = _make_web_ui(notifications)
    ui_obj.source_input.value = str(source)
    monkeypatch.setattr(main_web, "check_workspace_config", lambda path: _ok_result())
    monkeypatch.setattr(main_web, "_apply_settings", lambda settings: None)

    def fail_copy(source_dir: str, dest_dir: str) -> list[str]:
        raise PermissionError("拒绝访问")

    monkeypatch.setattr(main_web, "copy_images", fail_copy)

    asyncio.run(ui_obj._validate_candidate(str(root)))

    assert paths.workspace_dir() == workspace
    assert not (root / "images").exists()
    assert ui_obj._validating is False
    assert busy == [True, False]
    assert any("设置工作目录失败" in message for _, message in notifications)


def test_web_copy_keeps_busy_until_finished_and_switches_workspace(
        workspace, tmp_path, monkeypatch):
    from src import main_web

    root = tmp_path / "ws"
    root.mkdir()
    source = tmp_path / "photos"
    source.mkdir()
    (source / "a.jpg").write_bytes(b"a")
    notifications: list[tuple[str, str]] = []
    ui_obj, busy = _make_web_ui(notifications)
    ui_obj.source_input.value = str(source)
    monkeypatch.setattr(main_web, "check_workspace_config", lambda path: _ok_result())
    applied: list[Settings] = []
    monkeypatch.setattr(main_web, "_apply_settings", applied.append)
    real_copy = main_web.copy_images
    validating_during_copy: list[bool] = []

    def spy_copy(source_dir: str, dest_dir: str) -> list[str]:
        validating_during_copy.append(ui_obj._validating)
        return real_copy(source_dir, dest_dir)

    monkeypatch.setattr(main_web, "copy_images", spy_copy)

    asyncio.run(ui_obj._validate_candidate(str(root)))

    assert validating_during_copy == [True]
    assert busy == [True, False]
    assert paths.workspace_dir() == os.path.abspath(str(root))
    assert (Path(paths.images_dir()) / "a.jpg").exists()
    assert [settings.api_key for settings in applied] == ["sk-test"]


def test_web_rejects_images_file_without_switching_workspace(
        workspace, tmp_path, monkeypatch):
    from src import main_web

    root = tmp_path / "ws"
    root.mkdir()
    (root / "images").write_text("x", encoding="utf-8")
    notifications: list[tuple[str, str]] = []
    ui_obj, busy = _make_web_ui(notifications)
    monkeypatch.setattr(main_web, "check_workspace_config", lambda path: _ok_result())

    asyncio.run(ui_obj._validate_candidate(str(root)))

    assert paths.workspace_dir() == workspace
    assert busy == [True, False]
    assert any("images 不是文件夹" in message for _, message in notifications)
