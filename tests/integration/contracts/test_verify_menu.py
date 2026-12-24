# Copyright (C) 2026 Mason 朱懿
"""CLI 菜单契约：MENU 文案、CHOICES 集合、run_choice 分支三处必须同步。

CLI 新增选项时漏改任一处都不会报错（漏写分支会静默无反应），这里提前拦住。
"""
import ast
import re
from pathlib import Path

import pytest

from src import main_cli

CLI_PATH = Path(__file__).resolve().parents[3] / "src" / "main_cli.py"

pytestmark = pytest.mark.integration


def _menu_numbers_from(text: str) -> set[str]:
    return set(re.findall(r"^\s*(\d+)\.", text, re.M))


def _menu_numbers() -> set[str]:
    return _menu_numbers_from(main_cli.MENU)


def _run_choice_branches_from_source(source: str) -> set[str]:
    tree = ast.parse(source)
    func = next(node for node in ast.walk(tree)
                if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
                and node.name == "run_choice")
    branches: set[str] = set()
    for node in ast.walk(func):
        if (isinstance(node, ast.Compare)
                and isinstance(node.left, ast.Name) and node.left.id == "choice"
                and len(node.ops) == 1 and isinstance(node.ops[0], ast.Eq)
                and isinstance(node.comparators[0], ast.Constant)
                and isinstance(node.comparators[0].value, str)):
            branches.add(node.comparators[0].value)
    return branches


def test_menu_lists_exit_option_zero():
    assert "0" in _menu_numbers()


def test_menu_numbers_match_choices():
    assert _menu_numbers() - {"0"} == main_cli.CHOICES


def test_run_choice_covers_all_choices():
    branches = _run_choice_branches_from_source(CLI_PATH.read_text(encoding="utf-8"))
    assert branches == main_cli.CHOICES


def test_menu_gate_detects_mismatch():
    """负向对照：临时构造菜单编号与分支不一致的入口源码，确认门禁能识别。"""
    menu = "1. 甲\n2. 乙\n0. 退出"
    source = (
        "async def run_choice(choice):\n"
        "    if choice == '1':\n"
        "        pass\n"
    )
    assert _menu_numbers_from(menu) - {"0"} == {"1", "2"}
    assert _run_choice_branches_from_source(source) == {"1"}
    assert _run_choice_branches_from_source(source) != {"1", "2"}
