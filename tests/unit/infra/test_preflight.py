# Copyright (C) 2026 Mason 朱懿
"""启动预检：依赖可导入性检查。"""
import types

import pytest

from src.infra import preflight

pytestmark = pytest.mark.unit


def test_dependency_check_passes_for_builtin_module():
    assert preflight.check_dependencies(("json",)) == []


def test_dependency_check_reports_missing_module():
    missing = preflight.check_dependencies(("__no_such_module__",))
    assert len(missing) == 1 and "未安装" in missing[0]


def test_check_dependencies_reports_missing_transitive_dependency(monkeypatch):
    def fake_import(name):
        raise ModuleNotFoundError("No module named 'dep'", name="dep")

    monkeypatch.setattr(
        preflight, "importlib", types.SimpleNamespace(import_module=fake_import))
    assert preflight.check_dependencies(("pkg",)) == ["pkg（缺少依赖 dep）"]


def test_check_dependencies_reports_import_failure(monkeypatch):
    def fake_import(name):
        raise RuntimeError("boom")

    monkeypatch.setattr(
        preflight, "importlib", types.SimpleNamespace(import_module=fake_import))
    assert preflight.check_dependencies(("pkg",)) == ["pkg（导入失败：boom）"]


def test_run_dependency_check_exits_with_message_when_problems(monkeypatch, capsys):
    monkeypatch.setattr(
        preflight, "check_dependencies", lambda modules: ["openai（未安装）"])
    with pytest.raises(SystemExit) as excinfo:
        preflight.run_dependency_check()
    assert excinfo.value.code == 1
    out = capsys.readouterr().out
    assert "启动前依赖检查未通过" in out
    assert "openai（未安装）" in out
    assert "pip install -r src/requirements.txt" in out


def test_run_dependency_check_passes_for_cli(monkeypatch, capsys):
    monkeypatch.setattr(preflight, "check_dependencies", lambda modules: [])
    preflight.run_dependency_check()
    out = capsys.readouterr().out
    assert "启动前依赖检查：第三方依赖通过" in out
    assert "openai" in out
    assert "pdfpecker" in out
    assert "nicegui" not in out
