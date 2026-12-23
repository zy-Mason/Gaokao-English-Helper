# Copyright (C) 2026 Mason 朱懿
"""配置模块白盒：base_url 规范化对非法值与末尾斜杠的处理。"""
import pytest

from src.infra import config

pytestmark = pytest.mark.unit


@pytest.mark.parametrize("value", [
    "   ",
    "https://exa mple.com",
    "ftp://example.com",
    "https://",
    "https://example.com/?a=1",
    "https://example.com/#top",
])
def test_normalize_base_url_rejects_invalid(value):
    with pytest.raises(config.ConfigError):
        config._normalize_base_url(value, "测试配置")


@pytest.mark.parametrize(("value", "expected"), [
    ("https://example.com", "https://example.com/"),
    ("HTTPS://example.com/v1", "https://example.com/v1/"),
    ("http://example.com/api/", "http://example.com/api/"),
])
def test_normalize_base_url_adds_trailing_slash(value, expected):
    assert config._normalize_base_url(value, "测试配置") == expected
