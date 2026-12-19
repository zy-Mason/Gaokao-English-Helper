# Copyright (C) 2026 Mason 朱懿
"""命令行输入工具：全角归一化、正整数循环校验、yes/no 判定与故事篇数二次确认。"""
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


def test_ask_positive_int_reprompts_until_positive_integer(monkeypatch, capsys):
    prompts = _feed_inputs(monkeypatch, ["abc", "0", "３"])
    assert cli.ask_positive_int("数量：") == 3
    assert len(prompts) == 3
    assert capsys.readouterr().out.count("请输入一个正整数") == 2


def test_ask_word_num_reads_positive_integer(monkeypatch):
    prompts = _feed_inputs(monkeypatch, ["5"])
    assert cli.ask_word_num() == 5
    assert prompts == ["请输入要取出的单词数量："]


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


def test_ask_story_count_under_limit_skips_confirmation(monkeypatch, capsys):
    prompts = _feed_inputs(monkeypatch, ["2"])
    assert cli.ask_story_count(2) == 2
    assert prompts == ["请输入要并发生成的故事数量 n："]
    assert "并发上限" not in capsys.readouterr().out


def test_ask_story_count_over_limit_accepts_confirmation(monkeypatch, capsys):
    prompts = _feed_inputs(monkeypatch, ["6", "y"])
    assert cli.ask_story_count(5) == 6
    assert len(prompts) == 2
    assert "确定继续吗？" in prompts[1]
    out = capsys.readouterr().out
    assert "并发上限 5 篇，6 篇会排队分批生成，并产生相应费用" in out


def test_ask_story_count_over_limit_rejected_reprompts(monkeypatch):
    prompts = _feed_inputs(monkeypatch, ["6", "n", "3"])
    assert cli.ask_story_count(5) == 3
    assert prompts.count("请输入要并发生成的故事数量 n：") == 2
    assert sum("确定继续吗？" in prompt for prompt in prompts) == 1
