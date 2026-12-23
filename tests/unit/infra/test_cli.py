# Copyright (C) 2026 Mason 朱懿
"""命令行输入工具：全角归一化、正整数循环校验、yes/no 判定与故事篇数二次确认。"""
import logging

import pytest

from src.infra import cli

pytestmark = pytest.mark.unit


def _feed_inputs(monkeypatch, answers):
    """让 input 依次返回给定回答，并记录每次显示的提示语。"""
    answers_iter = iter(answers)
    prompts = []

    def fake_input(prompt: str = "") -> str:
        prompts.append(prompt)
        return next(answers_iter)

    monkeypatch.setattr("builtins.input", fake_input)
    return prompts


def test_normalize_digits_converts_fullwidth_and_superscript():
    assert cli.normalize_digits(" ９ ") == "9"
    assert cli.normalize_digits("²") == "2"


def test_ask_positive_int_reprompts_until_positive_integer(monkeypatch, caplog):
    prompts = _feed_inputs(monkeypatch, ["abc", "0", "３"])
    assert cli.ask_positive_int("数量：") == 3
    assert len(prompts) == 3
    assert [record.levelno for record in caplog.records] == [
        logging.INFO, logging.INFO]


def test_ask_word_num_reads_positive_integer(monkeypatch):
    prompts = _feed_inputs(monkeypatch, ["5"])
    assert cli.ask_word_num() == 5
    assert len(prompts) == 1


@pytest.mark.parametrize(("answer", "expected"), [
    ("y", True),
    ("YES", True),
    (" 是 ", True),
    ("n", False),
    ("", False),
    ("maybe", False),
])
def test_ask_yes_no_only_accepts_yes_forms(monkeypatch, answer, expected):
    _feed_inputs(monkeypatch, [answer])
    assert cli.ask_yes_no("继续吗？") is expected


def test_ask_story_count_under_limit_skips_confirmation(monkeypatch, caplog):
    prompts = _feed_inputs(monkeypatch, ["2"])
    assert cli.ask_story_count(2) == 2
    assert len(prompts) == 1
    assert not caplog.records


def test_ask_story_count_over_limit_accepts_confirmation(monkeypatch, caplog):
    prompts = _feed_inputs(monkeypatch, ["6", "y"])
    assert cli.ask_story_count(5) == 6
    assert len(prompts) == 2
    assert any(record.args == (5, 6) for record in caplog.records)


def test_ask_story_count_over_limit_rejected_reprompts(monkeypatch):
    prompts = _feed_inputs(monkeypatch, ["6", "n", "3"])
    assert cli.ask_story_count(5) == 3
    assert len(prompts) == 3
    assert prompts[0] == prompts[2]
