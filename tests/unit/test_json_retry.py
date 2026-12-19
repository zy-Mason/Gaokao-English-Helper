# Copyright (C) 2026 Mason 朱懿
"""JSON 容错：同一对话追问重发、parse 回调异常重试、条数校验与尝试耗尽报错。"""
import asyncio
from types import SimpleNamespace

import pytest

from src.flows import json_retry

pytestmark = pytest.mark.unit


def _fake_asks(monkeypatch, answers):
    """把 ask_ai_notool 换成按序返回固定内容的假实现，记录每次的 messages 快照与参数。"""
    calls = []

    async def fake(messages, **kwargs):
        calls.append(([dict(message) for message in messages], kwargs))
        return SimpleNamespace(content=answers.pop(0))

    monkeypatch.setattr(json_retry, "ask_ai_notool", fake)
    return calls


def test_first_valid_answer_returns_parse_without_retry(monkeypatch):
    calls = _fake_asks(monkeypatch, ['{"items": [{"en": "apple", "zh": "苹果"}]}'])
    messages = [{"role": "system", "content": "sys"}, {"role": "user", "content": "词条"}]
    result = asyncio.run(json_retry.ask_json_with_retry(
        messages, 1, "词条整理", "en、zh", 3,
        parse=lambda items: [item["en"] for item in items]))
    assert result == ["apple"]
    assert len(calls) == 1
    assert calls[0][1] == {"reasoning_effort": "low", "response_format": "json_object"}
    assert len(calls[0][0]) == 2 and len(messages) == 2


def test_count_mismatch_appends_assistant_and_user_correction(monkeypatch):
    first = '{"items": [{"en": "apple", "zh": "苹果"}]}'
    second = ('{"items": [{"en": "apple", "zh": "苹果"}, '
              '{"en": "banana", "zh": "香蕉"}]}')
    calls = _fake_asks(monkeypatch, [first, second])
    messages = [{"role": "system", "content": "sys"}, {"role": "user", "content": "词条"}]
    result = asyncio.run(json_retry.ask_json_with_retry(
        messages, 2, "打分", "en、zh、score", 3,
        parse=lambda items: [item["en"] for item in items]))
    assert result == ["apple", "banana"]
    assert len(calls) == 2
    assert calls[0][0] == messages[:2]
    retried = calls[1][0]
    assert len(retried) == 4
    assert retried[2] == {"role": "assistant", "content": first}
    assert retried[3]["role"] == "user"
    correction = retried[3]["content"]
    assert "返回了 1 项，与输入的 2 项不一致" in correction
    assert "全部 2 项" in correction
    assert "en、zh、score" in correction
    assert messages[2:] == retried[2:]


@pytest.mark.parametrize("exc_type", [ValueError, KeyError, AttributeError])
def test_parse_exception_triggers_retry(monkeypatch, exc_type):
    calls = _fake_asks(monkeypatch, ['{"items": [1]}', '{"items": [2]}'])
    attempts = 0

    def parse(items):
        nonlocal attempts
        attempts += 1
        if attempts == 1:
            raise exc_type("parse-bad")
        return items

    result = asyncio.run(json_retry.ask_json_with_retry(
        [{"role": "system", "content": "s"}, {"role": "user", "content": "u"}],
        1, "翻译", "en、zh", 3, parse=parse))
    assert result == [2]
    assert len(calls) == 2
    assert "parse-bad" in calls[1][0][-1]["content"]


def test_expected_none_skips_count_check(monkeypatch):
    calls = _fake_asks(
        monkeypatch, ['{"items": [{"en": "a"}, {"en": "b"}, {"en": "c"}]}'])
    result = asyncio.run(json_retry.ask_json_with_retry(
        [{"role": "user", "content": "u"}], None, "词条整理", "en、zh", 3,
        parse=lambda items: len(items)))
    assert result == 3
    assert len(calls) == 1


def test_missing_items_list_retries_with_non_count_correction(monkeypatch):
    calls = _fake_asks(monkeypatch, ['{"items": {}}', '{"items": [{"en": "a"}]}'])
    result = asyncio.run(json_retry.ask_json_with_retry(
        [{"role": "user", "content": "u"}], None, "词条整理", "en、zh", 3,
        parse=lambda items: len(items)))
    assert result == 1
    assert len(calls) == 2
    correction = calls[1][0][-1]["content"]
    assert "返回里缺少 items 列表" in correction
    assert "请输出一个 JSON 对象" in correction


def test_exhausted_attempts_raise_value_error(monkeypatch):
    calls = _fake_asks(monkeypatch, ['{"items": []}', '{"items": []}'])
    with pytest.raises(ValueError, match="共尝试 2 次仍不合格"):
        asyncio.run(json_retry.ask_json_with_retry(
            [{"role": "user", "content": "u"}], 1, "打分", "en、zh、score", 2,
            parse=lambda items: len(items)))
    assert len(calls) == 2


def test_empty_content_not_appended_as_assistant_message(monkeypatch):
    calls = _fake_asks(monkeypatch, ["", '{"items": [{"en": "a"}]}'])
    result = asyncio.run(json_retry.ask_json_with_retry(
        [{"role": "system", "content": "s"}, {"role": "user", "content": "u"}],
        1, "打分", "en、zh、score", 3, parse=lambda items: len(items)))
    assert result == 1
    assert [message["role"] for message in calls[1][0]] == ["system", "user", "user"]
    assert calls[1][0][-1]["content"].startswith("模型没有返回 JSON 对象")


def test_en_mismatch_triggers_retry(monkeypatch):
    first = ('{"items": [{"en": "banana", "zh": "香蕉"}, '
             '{"en": "apple", "zh": "苹果"}]}')
    second = ('{"items": [{"en": "apple", "zh": "苹果"}, '
              '{"en": "banana", "zh": "香蕉"}]}')
    calls = _fake_asks(monkeypatch, [first, second])
    result = asyncio.run(json_retry.ask_json_with_retry(
        [{"role": "user", "content": "u"}], 2, "打分", "en、zh、score", 3,
        parse=lambda items: [item["en"] for item in items],
        expected_en=["apple", "banana"]))
    assert result == ["apple", "banana"]
    assert len(calls) == 2
    assert "第 1 项 en 与输入不一致" in calls[1][0][-1]["content"]


def test_en_compared_ignoring_case_and_surrounding_space(monkeypatch):
    calls = _fake_asks(monkeypatch, ['{"items": [{"en": " Apple ", "zh": "苹果"}]}'])
    result = asyncio.run(json_retry.ask_json_with_retry(
        [{"role": "user", "content": "u"}], 1, "打分", "en、zh、score", 3,
        parse=lambda items: [item["zh"] for item in items],
        expected_en=["apple"]))
    assert result == ["苹果"]
    assert len(calls) == 1


def test_expected_en_count_mismatch_retries_without_expected(monkeypatch):
    calls = _fake_asks(monkeypatch, ['{"items": [{"en": "apple"}]}',
                                     ('{"items": [{"en": "apple"}, '
                                      '{"en": "banana"}]}')])
    result = asyncio.run(json_retry.ask_json_with_retry(
        [{"role": "user", "content": "u"}], None, "翻译", "en、zh", 3,
        parse=lambda items: [item["en"] for item in items],
        expected_en=["apple", "banana"]))
    assert result == ["apple", "banana"]
    assert len(calls) == 2
    assert "你返回了 1 项，与输入的 2 项不一致" in calls[1][0][-1]["content"]


def test_en_mismatch_exhausted_raises_value_error(monkeypatch):
    calls = _fake_asks(monkeypatch, ['{"items": [{"en": "berry"}]}'] * 2)
    with pytest.raises(ValueError, match="共尝试 2 次仍不合格：第 1 项 en 与输入不一致"):
        asyncio.run(json_retry.ask_json_with_retry(
            [{"role": "user", "content": "u"}], 1, "打分", "en、zh、score", 2,
            parse=lambda items: len(items), expected_en=["apple"]))
    assert len(calls) == 2
