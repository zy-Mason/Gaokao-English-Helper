# Copyright (C) 2026 Mason 朱懿
"""模型客户端日志白盒：用量/推理摘要/失败与配置变更记录到统一日志。"""
import asyncio
import logging
from types import SimpleNamespace

import pytest

from src.infra import log as log_mod
from src.llm import client

pytestmark = pytest.mark.integration


class _Collector(logging.Handler):
    """收集进入 src 日志树的记录，直接断言结构字段，不绑日志文案。"""

    def __init__(self) -> None:
        super().__init__(level=logging.DEBUG)
        self.records: list[logging.LogRecord] = []

    def emit(self, record: logging.LogRecord) -> None:
        self.records.append(record)


class _FakeClient:
    """假模型客户端：成功返回固定响应或抛出指定异常。"""

    def __init__(self, response: object = None, error: Exception | None = None) -> None:
        self._response = response
        self._error = error
        self.chat = SimpleNamespace(completions=self)

    async def create(self, **kwargs: object) -> object:
        if self._error is not None:
            raise self._error
        return self._response


def _capture(monkeypatch) -> _Collector:
    collector = _Collector()
    logging.getLogger("src").addHandler(collector)
    return collector


def test_client_logs_usage_reasoning_and_request_failure(monkeypatch):
    monkeypatch.setenv(log_mod.LOG_LEVEL_ENV, "DEBUG")
    monkeypatch.setenv("DEBUG", "true")
    monkeypatch.setattr(client, "_MODEL", "test-model")
    log_mod.configure_logging()
    collector = _capture(monkeypatch)

    usage = SimpleNamespace(
        prompt_cache_hit_tokens=3, prompt_cache_miss_tokens=4, total_tokens=10,
        completion_tokens=6,
        completion_tokens_details=SimpleNamespace(
            reasoning_tokens=2, safety_tokens=1))
    reasoning = "thinking" * 1000
    message = SimpleNamespace(content="hello", reasoning_content=reasoning)
    response = SimpleNamespace(usage=usage, choices=[SimpleNamespace(message=message)])
    monkeypatch.setattr(client, "_get_client", lambda: _FakeClient(response=response))
    answer = asyncio.run(client.ask_ai_notool(
        [{"role": "user", "content": "hi"}], reasoning_effort="low"))
    assert answer.content == "hello"

    # 无 usage 的分支也不应报错
    no_usage = SimpleNamespace(
        usage=None, choices=[SimpleNamespace(message=SimpleNamespace(content="ok"))])
    client._log_usage(no_usage, 0.1, "low", "json_object")

    monkeypatch.setattr(
        client, "_get_client", lambda: _FakeClient(error=RuntimeError("boom")))
    with pytest.raises(RuntimeError, match="boom"):
        asyncio.run(client.ask_ai_notool([{"role": "user", "content": "hi"}]))

    client_records = [record for record in collector.records
                      if record.name == "src.llm.client"]
    assert any(getattr(record, "args", None)
               and len(record.args) == 11
               and record.args[:3] == ("test-model", "low", "text")
               and record.args[4:] == (10, 3, 4, 2, 1, 3, 6)
               for record in client_records)
    assert any(getattr(record, "args", None)
               and len(record.args) == 4
               and record.args[0] == "test-model"
               and record.args[2] == "json_object"
               for record in client_records)
    assert any(getattr(record, "args", None)
               and len(record.args) == 2
               and record.args[0] == reasoning[:4000]
               and record.args[1]
               for record in client_records)
    errors = [record for record in client_records if record.levelno == logging.ERROR]
    assert len(errors) == 1
    assert errors[0].args[:3] == ("test-model", "high", "text")
    assert errors[0].exc_info is not None
    assert isinstance(errors[0].exc_info[1], RuntimeError)


def test_client_configure_logs_without_api_key(monkeypatch):
    monkeypatch.setenv(log_mod.LOG_LEVEL_ENV, "INFO")
    log_mod.configure_logging()
    collector = _capture(monkeypatch)
    old = (client._API_KEY, client._BASE_URL, client._MODEL, client._client)
    try:
        client.configure("sk-secret-value", "https://example.com/", "test-model")
    finally:
        client._API_KEY, client._BASE_URL, client._MODEL, client._client = old

    records = [record for record in collector.records
               if record.name == "src.llm.client"]
    assert records
    record = records[0]
    assert record.levelno == logging.INFO
    assert record.args[:2] == ("https://example.com/", "test-model")
    assert "sk-secret-value" not in record.getMessage()
