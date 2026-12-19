# Copyright (C) 2026 Mason 朱懿
"""配置：模板生成、向上查找、空值合并与本地 Key 判定（不发起网络请求）。"""
import os

import pytest

from src.infra import config

RAW_SAMPLE = {
    "api_key": "",
    "base_url": "https://example.com/api",
    "model": "",
    "prompts": {"story_maker": "自定义故事", "ranker": "", "jsoner": "   "},
}


@pytest.fixture(autouse=True)
def _isolate_env(monkeypatch):
    """屏蔽宿主环境的 API Key，避免干扰空值回退断言。"""
    monkeypatch.delenv(config.API_KEY_ENV, raising=False)


def test_template_written_to_workspace_root(tmp_path):
    ws = tmp_path / "notes"
    ws.mkdir()
    path, upper = config.create_template(str(ws))
    assert os.path.basename(path) == config.CONFIG_FILENAME
    assert upper is None


def test_template_fields_match_contract(tmp_path):
    ws = tmp_path / "ws"
    ws.mkdir()
    path, _ = config.create_template(str(ws))
    data = config.load_config(path)
    assert sorted(data) == sorted(config.TOP_LEVEL_KEYS)
    assert data["base_url"] == config.DEFAULT_BASE_URL
    assert data["model"] == config.DEFAULT_MODEL
    assert data["api_key"] == ""
    assert sorted(data["prompts"]) == sorted(config.PROMPT_KEYS)
    assert all(value == "" for value in data["prompts"].values())


def test_create_template_refuses_overwrite(tmp_path):
    ws = tmp_path / "ws"
    ws.mkdir()
    config.create_template(str(ws))
    with pytest.raises(config.ConfigError):
        config.create_template(str(ws))


def test_resolve_settings_fallbacks_and_prompt_override(tmp_path, monkeypatch):
    ws = tmp_path / "ws"
    ws.mkdir()
    path, _ = config.create_template(str(ws))
    monkeypatch.setenv(config.API_KEY_ENV, "sk-env")
    settings = config.resolve_settings(path, dict(RAW_SAMPLE))
    assert settings.api_key == "sk-env"
    assert settings.base_url == "https://example.com/api/"
    assert settings.model == config.DEFAULT_MODEL
    assert settings.prompts == {"story_maker": "自定义故事"}


def test_file_api_key_beats_env(tmp_path, monkeypatch):
    ws = tmp_path / "ws"
    ws.mkdir()
    path, _ = config.create_template(str(ws))
    monkeypatch.setenv(config.API_KEY_ENV, "sk-env")
    settings = config.resolve_settings(path, {**RAW_SAMPLE, "api_key": "sk-file"})
    assert settings.api_key == "sk-file"


def test_unknown_field_raises(tmp_path):
    bad = tmp_path / "bad.json"
    bad.write_text('{"unknown": 1}', encoding="utf-8")
    with pytest.raises(config.ConfigError):
        config.load_config(str(bad))


def test_discover_config_finds_nearest(tmp_path):
    parent = tmp_path / "parent"
    child = parent / "child"
    child.mkdir(parents=True)
    parent_cfg = parent / config.CONFIG_FILENAME
    parent_cfg.write_text('{"api_key": "sk-parent"}', encoding="utf-8")
    assert config.discover_config(str(child)) == str(parent_cfg)


def test_create_template_reports_upper_config(tmp_path):
    parent = tmp_path / "parent"
    child = parent / "child"
    child.mkdir(parents=True)
    parent_cfg = parent / config.CONFIG_FILENAME
    parent_cfg.write_text('{"api_key": "sk-parent"}', encoding="utf-8")
    _, upper = config.create_template(str(child))
    assert upper == str(parent_cfg)


def test_check_api_key_local_verdicts():
    assert config.check_api_key(config.DEFAULT_BASE_URL, "").kind == "missing"
    assert config.check_api_key(config.DEFAULT_BASE_URL, "sk-a b").kind == "invalid"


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
