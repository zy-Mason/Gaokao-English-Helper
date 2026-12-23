# Copyright (C) 2026 Mason 朱懿
"""Web 工作目录设置白盒：不建页面直接驱动 WebUI 的校验流程，验证 busy 状态、通知与不切换目录。"""
import asyncio
import os
import types
from pathlib import Path

import pytest

from src import main_web
from src.infra import paths
from src.infra.config import ConfigCheckResult, Settings

pytestmark = pytest.mark.integration


def _ok_result() -> ConfigCheckResult:
    """一份校验通过的假配置结果，避免 Web 流程测试真的去联网校验 Key。"""
    return ConfigCheckResult(
        ok=True,
        settings=Settings(path=None, api_key="sk-test",
                          base_url="https://example.com/", model="m"),
        error="", config_path=None, created_template=None)


def _make_web_ui(notifications: list[tuple[str, str]]) -> tuple[object, list[bool]]:
    """不构建页面的 WebUI 实例：只带上 _validate_candidate 需要的字段与打桩方法。"""
    ui_obj = main_web.WebUI.__new__(main_web.WebUI)
    ui_obj._validating = False
    ui_obj._fail_dialog = None
    ui_obj.source_input = types.SimpleNamespace(value="")
    busy: list[bool] = []
    ui_obj._set_form_busy = busy.append
    ui_obj.refresh_status = lambda: None
    ui_obj._notify = lambda message, kind="info": notifications.append((kind, message))
    return ui_obj, busy


def _candidate(tmp_path: Path):
    root = tmp_path / "ws"
    root.mkdir()
    source = tmp_path / "photos"
    source.mkdir()
    (source / "a.jpg").write_bytes(b"a")
    return root, source


def test_web_copy_failure_keeps_workspace_and_releases_busy(
        workspace, tmp_path, monkeypatch):
    root, source = _candidate(tmp_path)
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
    assert notifications[-1][0] == "negative"


def test_web_copy_keeps_busy_until_finished_and_switches_workspace(
        workspace, tmp_path, monkeypatch):
    root, source = _candidate(tmp_path)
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
    root = tmp_path / "ws"
    root.mkdir()
    (root / "images").write_text("x", encoding="utf-8")
    notifications: list[tuple[str, str]] = []
    ui_obj, busy = _make_web_ui(notifications)
    monkeypatch.setattr(main_web, "check_workspace_config", lambda path: _ok_result())

    asyncio.run(ui_obj._validate_candidate(str(root)))

    assert paths.workspace_dir() == workspace
    assert busy == [True, False]
    assert notifications[-1][0] == "negative"
