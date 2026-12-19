# Copyright (C) 2026 Mason 朱懿
"""在线冒烟：验证当前生效的 API Key 能访问模型服务（只查 /models，不消耗 token）。"""
from __future__ import annotations

import pytest

from src.infra import config

pytestmark = pytest.mark.live


def test_live_api_key_valid(live_settings: config.Settings) -> None:
    result = config.check_api_key(live_settings.base_url, live_settings.api_key)
    source = live_settings.path or f"环境变量 {config.API_KEY_ENV}"
    assert result.ok, (
        f"{result.message}（配置来源：{source}，base_url={live_settings.base_url}）"
    )
