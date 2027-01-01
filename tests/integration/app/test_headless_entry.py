# Copyright (C) 2026 Mason 朱懿
"""Headless 入口：参数与解析失败退出码、stdout JSON 摘要、执行阶段映射与日志隔离。"""
import json

import pytest

from src import main_headless
from src.flows import headless

pytestmark = pytest.mark.integration


@pytest.fixture(autouse=True)
def _skip_dependency_check(monkeypatch):
    """跳过第三方依赖检查，离线测试环境不需要 pdfpecker。"""
    monkeypatch.setattr(main_headless, "check_dependencies", lambda modules: [])


def _read_stdout_json(capsys) -> dict[str, object]:
    """读取 stdout 的 JSON 摘要，并确认 stdout 只有这一行 JSON。"""
    captured = capsys.readouterr()
    lines = [line for line in captured.out.splitlines() if line.strip()]
    assert len(lines) == 1, captured.out
    return json.loads(lines[0])


def test_main_requires_single_argument(capsys):
    code = main_headless.main([])
    payload = _read_stdout_json(capsys)
    assert code == 2
    assert payload["ok"] is False and payload["stage"] == "parse"
    assert "用法" in str(payload["error"])


def test_main_rejects_dependency_failure(monkeypatch, capsys):
    monkeypatch.setattr(main_headless, "check_dependencies",
                        lambda modules: ["pdfpecker（未安装）"])
    code = main_headless.main(["/data/task.json"])
    payload = _read_stdout_json(capsys)
    assert code == 1
    assert payload["stage"] == "setup"
    assert "依赖检查未通过" in str(payload["error"])


def test_main_rejects_invalid_task_json(tmp_path, capsys):
    ws = tmp_path / "ws"
    (ws / "data" / "source").mkdir(parents=True)
    (ws / "data" / "source" / "unit1.jpg").write_bytes(b"img")
    task_file = ws / "task.json"
    task_file.write_text("{broken", encoding="utf-8")
    code = main_headless.main([str(task_file)])
    payload = _read_stdout_json(capsys)
    assert code == 2
    assert payload["stage"] == "parse"
    assert "语法错误" in str(payload["error"])


def test_main_accepts_task_json_outside_workspace(tmp_path, monkeypatch, capsys):
    ws = tmp_path / "ws"
    (ws / "data" / "source").mkdir(parents=True)
    (ws / "data" / "source" / "unit1.jpg").write_bytes(b"img")
    outside = tmp_path / "task.json"
    outside.write_text(json.dumps({
        "workspace": str(ws),
        "tasks": [{"action": "ocr"}],
    }), encoding="utf-8")
    seen: list[headless.TaskPlan] = []

    async def fake_execute(plan: headless.TaskPlan) -> headless.ExecutionResult:
        seen.append(plan)
        return headless.ExecutionResult(
            True, "", "", (headless.TaskResult("ocr", True),))

    monkeypatch.setattr(headless, "execute_plan", fake_execute)
    code = main_headless.main([str(outside)])
    payload = _read_stdout_json(capsys)
    assert code == 0
    assert payload["ok"] is True
    assert seen and seen[0].workspace == str(ws)


def test_main_runs_plan_and_prints_summary(tmp_path, monkeypatch, capsys):
    ws = tmp_path / "ws"
    (ws / "data" / "source").mkdir(parents=True)
    (ws / "data" / "source" / "unit1.jpg").write_bytes(b"img")
    task_file = ws / "task.json"
    task_file.write_text(json.dumps({
        "workspace": str(ws),
        "tasks": [{"action": "ocr"}, {"action": "rank"}],
    }), encoding="utf-8")
    seen: list[headless.TaskPlan] = []

    async def fake_execute(plan: headless.TaskPlan) -> headless.ExecutionResult:
        seen.append(plan)
        from src.infra.log import ui_log
        ui_log("流程输出不应进入 stdout")
        return headless.ExecutionResult(
            True, "", "",
            (headless.TaskResult("ocr", True), headless.TaskResult("rank", True)))

    monkeypatch.setattr(headless, "execute_plan", fake_execute)
    code = main_headless.main([str(task_file)])
    captured = capsys.readouterr()
    assert code == 0
    payload = json.loads(captured.out.strip())
    assert payload["ok"] is True
    assert [item["action"] for item in payload["tasks"]] == ["ocr", "rank"]
    assert seen and [task.action for task in seen[0].tasks] == ["ocr", "rank"]
    # 流程的界面文案被引导到 stderr，stdout 只保留 JSON 摘要
    assert "流程输出不应进入 stdout" in captured.err


@pytest.mark.parametrize(("stage", "expected"), [("execute", 3), ("config", 1)])
def test_main_maps_execution_failure_to_exit_code(tmp_path, monkeypatch, capsys,
                                                  stage, expected):
    ws = tmp_path / "ws"
    (ws / "data" / "source").mkdir(parents=True)
    (ws / "data" / "source" / "unit1.jpg").write_bytes(b"img")
    task_file = ws / "task.json"
    task_file.write_text(json.dumps({
        "workspace": str(ws),
        "tasks": [{"action": "ocr"}],
    }), encoding="utf-8")

    async def fail(plan: headless.TaskPlan) -> headless.ExecutionResult:
        return headless.ExecutionResult(
            False, stage, "something failed",
            (headless.TaskResult("ocr", False, "something failed"),))

    monkeypatch.setattr(headless, "execute_plan", fail)
    code = main_headless.main([str(task_file)])
    captured = capsys.readouterr()
    payload = json.loads(captured.out.strip())
    assert code == expected
    assert payload["ok"] is False and payload["stage"] == stage
    assert "something failed" in captured.err
