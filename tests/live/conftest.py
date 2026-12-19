# Copyright (C) 2026 Mason 朱懿
"""在线测试夹具：使用真实配置与真实模型服务，不替换任何外部调用。

配置查找沿用应用规则：从仓库根目录向上查找 geh_settings.json；找不到时
由环境变量 DEEPSEEK_API_KEY 提供 Key，其余字段用内置默认值。
"""
from __future__ import annotations

from pathlib import Path

import pytest

from src.infra import config
from src.llm import client

ROOT = Path(__file__).resolve().parents[2]


@pytest.fixture(scope="session")
def live_settings() -> config.Settings:
    """加载真实生效配置并应用到 llm 层；缺 Key 或配置非法时直接失败并给出指引。"""
    path = config.discover_config(str(ROOT))
    try:
        raw = config.load_config(path) if path else {}
        settings = config.resolve_settings(path, raw)
    except config.ConfigError as exc:
        pytest.fail(f"在线测试配置无效：{exc}", pytrace=False)
    if not settings.api_key:
        pytest.fail(
            "未找到可用 API Key：请在 "
            f"{ROOT / config.CONFIG_FILENAME} 的 api_key 填写真实 Key，"
            f"或设置环境变量 {config.API_KEY_ENV} 后重新运行。",
            pytrace=False,
        )
    client.configure(settings.api_key, settings.base_url, settings.model)
    return settings
