# Copyright (C) 2026 Mason 朱懿
"""配置纯逻辑：模板生成、解析校验、base_url/model 规范化与 Key 判定（网络用假 urlopen 隔离）。"""
import os
import urllib.error
import urllib.request

import pytest

from src.infra import config

pytestmark = pytest.mark.unit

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


def test_load_config_reports_missing_file(tmp_path):
    with pytest.raises(config.ConfigError) as excinfo:
        config.load_config(str(tmp_path / "missing.json"))
    assert "读取配置文件失败" in str(excinfo.value)


@pytest.mark.parametrize(("content", "fragment"), [
    ("{broken json", "JSON 语法错误"),
    ("[]", "顶层必须是 JSON 对象"),
    ('{"api_key": 1}', "字段 api_key 必须是字符串"),
    ('{"base_url": []}', "字段 base_url 必须是字符串"),
    ('{"model": true}', "字段 model 必须是字符串"),
    ('{"prompts": []}', "字段 prompts 必须是对象"),
    ('{"prompts": {"unknown": ""}}', "prompts 存在未知字段"),
    ('{"prompts": {"ocrer": 1}}', "prompts.ocrer 必须是字符串"),
])
def test_load_config_rejects_malformed_content(tmp_path, content, fragment):
    path = tmp_path / "bad.json"
    path.write_text(content, encoding="utf-8")
    with pytest.raises(config.ConfigError) as excinfo:
        config.load_config(str(path))
    message = str(excinfo.value)
    assert fragment in message
    if fragment == "JSON 语法错误":
        assert "行第" in message


@pytest.mark.parametrize(("value", "fragment"), [
    ("   ", "不能为空白字符串"),
    ("https://exa mple.com", "不能包含空白字符"),
    ("ftp://example.com", "必须是 http:// 或 https:// 开头"),
    ("https://", "必须是 http:// 或 https:// 开头"),
    ("https://example.com/?a=1", "不能包含查询参数或片段"),
    ("https://example.com/#top", "不能包含查询参数或片段"),
])
def test_normalize_base_url_rejects_invalid(value, fragment):
    with pytest.raises(config.ConfigError) as excinfo:
        config._normalize_base_url(value, "测试配置")
    message = str(excinfo.value)
    assert fragment in message
    assert message.startswith("测试配置：")


@pytest.mark.parametrize(("value", "expected"), [
    ("https://example.com", "https://example.com/"),
    ("HTTPS://example.com/v1", "https://example.com/v1/"),
    ("http://example.com/api/", "http://example.com/api/"),
])
def test_normalize_base_url_adds_trailing_slash(value, expected):
    assert config._normalize_base_url(value, "测试配置") == expected


@pytest.mark.parametrize("model", ["   ", "deep seek"])
def test_resolve_settings_rejects_invalid_model(model):
    with pytest.raises(config.ConfigError):
        config.resolve_settings("cfg.json", {"model": model})


def test_resolve_settings_strips_model():
    settings = config.resolve_settings(
        "cfg.json", {"model": "  custom-model  ", "base_url": "https://example.com"})
    assert settings.model == "custom-model"
    assert settings.base_url == "https://example.com/"


class _FakeHTTPResponse:
    """模拟 urlopen 返回的上下文管理器响应。"""

    def __init__(self, status: int) -> None:
        self.status = status

    def __enter__(self) -> "_FakeHTTPResponse":
        return self

    def __exit__(self, *exc: object) -> bool:
        return False


def _patch_urlopen(monkeypatch, outcome):
    captured = {}

    def fake_urlopen(request, timeout=None):
        captured["url"] = request.full_url
        captured["auth"] = request.get_header("Authorization")
        captured["timeout"] = timeout
        if isinstance(outcome, BaseException):
            raise outcome
        return _FakeHTTPResponse(outcome)

    monkeypatch.setattr(urllib.request, "urlopen", fake_urlopen)
    return captured


def test_check_api_key_ok_requests_models_endpoint(monkeypatch):
    captured = _patch_urlopen(monkeypatch, 200)
    result = config.check_api_key("https://example.com/v1/", "sk-test")
    assert result.ok and result.kind == "ok"
    assert captured == {
        "url": "https://example.com/v1/models",
        "auth": "Bearer sk-test",
        "timeout": config.API_KEY_TIMEOUT,
    }


@pytest.mark.parametrize(("code", "kind"), [
    (401, "invalid"),
    (403, "invalid"),
    (402, "insufficient"),
    (429, "http_error"),
    (500, "http_error"),
])
def test_check_api_key_maps_http_errors(monkeypatch, code, kind):
    _patch_urlopen(monkeypatch, urllib.error.HTTPError(
        "https://example.com/models", code, "error", {}, None))
    result = config.check_api_key("https://example.com/", "sk-test")
    assert result.kind == kind
    assert not result.ok
    assert f"HTTP {code}" in result.message


@pytest.mark.parametrize("outcome_factory", [
    lambda: urllib.error.URLError("域名解析失败"),
    lambda: TimeoutError("timed out"),
])
def test_check_api_key_maps_network_failures(monkeypatch, outcome_factory):
    _patch_urlopen(monkeypatch, outcome_factory())
    result = config.check_api_key("https://example.com/", "sk-test")
    assert result.kind == "network"
    assert not result.ok
    assert "无法连接模型服务" in result.message


def test_check_api_key_maps_unexpected_status(monkeypatch):
    _patch_urlopen(monkeypatch, 204)
    result = config.check_api_key("https://example.com/", "sk-test")
    assert result.kind == "http_error"
    assert "HTTP 204" in result.message


def test_guide_text_for_created_template():
    path = "/workspace/geh_settings.json"
    result = config.ConfigCheckResult(False, None, "err", path, path)
    text = config.guide_text(result)
    assert f"已在工作目录生成配置文件模板：{path}" in text
    assert "当前配置文件" not in text
    assert (f"修改配置文件中的 api_key，或设置环境变量 "
            f"{config.API_KEY_ENV}") in text


def test_guide_text_for_existing_config():
    path = "/workspace/geh_settings.json"
    result = config.ConfigCheckResult(False, None, "err", path, None)
    text = config.guide_text(result)
    assert f"当前配置文件：{path}" in text
    assert "已在工作目录生成" not in text
    assert "修改配置文件中的 api_key" in text


def test_guide_text_for_network_failure_without_config():
    result = config.ConfigCheckResult(False, None, "网络不可用", None, None)
    text = config.guide_text(result)
    assert "请检查网络连接后重试" in text
    assert config.CONFIG_FILENAME in text
    assert config.API_KEY_ENV in text
    assert "修改配置文件" not in text
