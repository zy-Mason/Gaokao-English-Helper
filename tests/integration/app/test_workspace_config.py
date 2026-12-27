# Copyright (C) 2026 Mason 朱懿
"""工作目录配置链路：查找配置文件、合并配置、校验 Key，并按失败类型决定是否自动生成模板。"""
import os

import pytest

from src.infra import config

pytestmark = pytest.mark.integration


@pytest.fixture(autouse=True)
def _isolate_env(monkeypatch):
    """屏蔽宿主环境的 API Key，避免干扰“无配置且 Key 缺失”的建模板断言。"""
    monkeypatch.delenv(config.API_KEY_ENV, raising=False)


def test_check_workspace_config_creates_template_when_no_config(tmp_path):
    ws = tmp_path / "ws"
    ws.mkdir()
    result = config.check_workspace_config(str(ws))
    assert not result.ok
    assert result.created_template == os.path.join(str(ws), config.CONFIG_FILENAME)
    assert os.path.isfile(result.created_template)


def test_check_workspace_config_keeps_existing_config_untouched(tmp_path):
    ws = tmp_path / "ws"
    ws.mkdir()
    cfg = ws / config.CONFIG_FILENAME
    original = '{"api_key": ""}'
    cfg.write_text(original, encoding="utf-8")
    result = config.check_workspace_config(str(ws))
    assert not result.ok
    assert result.created_template is None
    assert result.config_path == str(cfg)
    assert cfg.read_text(encoding="utf-8") == original


def test_check_workspace_config_existing_broken_json_reports_error(tmp_path):
    ws = tmp_path / "ws"
    ws.mkdir()
    cfg = ws / config.CONFIG_FILENAME
    cfg.write_text("{broken", encoding="utf-8")
    result = config.check_workspace_config(str(ws))
    assert not result.ok and result.settings is None
    assert result.config_path == str(cfg) and result.created_template is None
    assert "JSON 语法错误" in result.error


def test_check_workspace_config_broken_prompt_file_reports_error(tmp_path):
    ws = tmp_path / "ws"
    ws.mkdir()
    cfg = ws / config.CONFIG_FILENAME
    missing = tmp_path / "missing.md"
    cfg.write_text(
        '{"api_key": "sk-test", "prompts": {"story_maker": "%s"}}' % missing,
        encoding="utf-8")
    result = config.check_workspace_config(str(ws))
    assert not result.ok and result.settings is None
    assert result.created_template is None
    assert "prompts.story_maker" in result.error
    assert "不存在或不是文件" in result.error


def test_check_workspace_config_existing_valid_config_ok(tmp_path, monkeypatch):
    ws = tmp_path / "ws"
    ws.mkdir()
    cfg = ws / config.CONFIG_FILENAME
    cfg.write_text(
        '{"api_key": "sk-test", "base_url": "https://example.com", "model": "custom"}',
        encoding="utf-8")
    calls = []

    def fake_check(base_url: str, api_key: str) -> config.KeyCheckResult:
        calls.append((base_url, api_key))
        return config.KeyCheckResult("ok", "API Key 有效")

    monkeypatch.setattr(config, "check_api_key", fake_check)
    result = config.check_workspace_config(str(ws))
    assert result.ok
    assert result.error == ""
    assert result.config_path == str(cfg)
    assert result.created_template is None
    assert calls == [("https://example.com/", "sk-test")]
    assert result.settings is not None and result.settings.model == "custom"


def test_check_workspace_config_no_config_env_key_ok(tmp_path, monkeypatch):
    ws = tmp_path / "ws"
    ws.mkdir()
    monkeypatch.setenv(config.API_KEY_ENV, "sk-env")
    monkeypatch.setattr(
        config, "check_api_key",
        lambda base, key: config.KeyCheckResult("ok", "API Key 有效"))
    result = config.check_workspace_config(str(ws))
    assert result.ok
    assert result.settings is not None and result.settings.api_key == "sk-env"
    assert result.settings.path is None
    assert result.config_path is None and result.created_template is None
    assert not (ws / config.CONFIG_FILENAME).exists()


def test_check_workspace_config_no_config_invalid_creates_template(tmp_path, monkeypatch):
    ws = tmp_path / "ws"
    ws.mkdir()
    monkeypatch.setattr(
        config, "check_api_key",
        lambda base, key: config.KeyCheckResult("invalid", "API Key 无效"))
    result = config.check_workspace_config(str(ws))
    expected = str(ws / config.CONFIG_FILENAME)
    assert not result.ok
    assert result.created_template == expected and result.config_path == expected
    assert os.path.isfile(expected)
    assert "API Key 无效" in result.error


def test_check_workspace_config_no_config_network_failure_skips_template(
        tmp_path, monkeypatch):
    ws = tmp_path / "ws"
    ws.mkdir()
    monkeypatch.setattr(
        config, "check_api_key",
        lambda base, key: config.KeyCheckResult("network", "无法连接模型服务"))
    result = config.check_workspace_config(str(ws))
    assert not result.ok
    assert result.created_template is None and result.config_path is None
    assert "无法连接模型服务" in result.error
    assert not (ws / config.CONFIG_FILENAME).exists()


def test_check_workspace_config_reports_template_write_failure(tmp_path, monkeypatch):
    ws = tmp_path / "ws"
    ws.mkdir()
    monkeypatch.setattr(
        config, "check_api_key",
        lambda base, key: config.KeyCheckResult("missing", "未配置 API Key"))

    def fail_create(root):
        raise config.ConfigError("磁盘只读")

    monkeypatch.setattr(config, "create_template", fail_create)
    result = config.check_workspace_config(str(ws))
    assert not result.ok and result.created_template is None
    assert "未配置 API Key" in result.error
    assert "自动创建模板失败：磁盘只读" in result.error
