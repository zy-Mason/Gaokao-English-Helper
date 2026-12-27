# Copyright (C) 2026 Mason 朱懿
"""Headless 计划执行：工作目录与配置准备、动作分发顺序、失败即停与图片来源复制。"""
import asyncio

import pytest

from src.flows import headless
from src.infra.config import ConfigCheckResult, Settings

pytestmark = pytest.mark.integration


def _ok_settings(ws: str) -> ConfigCheckResult:
    """构造校验通过的配置结果，避免真实网络校验。"""
    settings = Settings(ws, "sk-test", "https://example.com/", "model")
    return ConfigCheckResult(True, settings, "", ws, None)


def _patch_config(monkeypatch, ws: str) -> list[str]:
    """把配置校验与模型配置应用替换为记录调用，返回调用记录。"""
    calls: list[str] = []

    def fake_check(root: str) -> ConfigCheckResult:
        calls.append("config")
        return _ok_settings(ws)

    monkeypatch.setattr(headless, "check_workspace_config", fake_check)
    monkeypatch.setattr(headless, "configure_client",
                        lambda *args: calls.append("client"))
    monkeypatch.setattr(headless, "configure_prompts",
                        lambda prompts: calls.append("prompts"))
    monkeypatch.setattr(headless, "configure_story_names",
                        lambda names: calls.append("names"))
    return calls


def test_execute_plan_runs_tasks_in_order(tmp_path, monkeypatch):
    ws = tmp_path / "ws"
    (ws / "images").mkdir(parents=True)
    events: list[object] = []

    async def fake_recognize() -> str:
        events.append("ocr")
        return str(ws)

    async def fake_rank() -> list[object]:
        events.append("rank")
        return []

    async def fake_writing() -> None:
        events.append("writing")

    async def fake_story_pdf(word_num: int, pool_num: int | None = None,
                             count: int = 1) -> None:
        events.append(("story_to_pdf", word_num, pool_num, count))

    async def fake_make_stories(word_num: int, pool_num: int | None = None,
                                count: int = 1) -> list[str]:
        events.append(("make_stories", word_num, pool_num, count))
        return []

    def fake_merge() -> None:
        events.append("merge")

    def fake_pdf() -> tuple[list[str], list[str]]:
        events.append("pdf")
        return [], []

    monkeypatch.setattr(headless, "recognize_images", fake_recognize)
    monkeypatch.setattr(headless, "rank_library", fake_rank)
    monkeypatch.setattr(headless, "writing_to_pdf", fake_writing)
    monkeypatch.setattr(headless, "story_to_pdf", fake_story_pdf)
    monkeypatch.setattr(headless, "make_stories", fake_make_stories)
    monkeypatch.setattr(headless, "md_dir_to_single_pdf", fake_merge)
    monkeypatch.setattr(headless, "md_dir_to_pdf", fake_pdf)
    calls = _patch_config(monkeypatch, str(ws))
    plan = headless.build_plan({
        "workspace": str(ws),
        "tasks": [
            {"action": "ocr"},
            {"action": "rank"},
            {"action": "writing"},
            {"action": "story", "pool_num": 60, "word_num": 10, "count": 2,
             "pdf": True},
            {"action": "story", "pool_num": 30, "word_num": 5},
            {"action": "dictation_en"},
            {"action": "pdf"},
            {"action": "merge"},
        ],
    })
    monkeypatch.setattr(headless, "dictation_all",
                        _async_recorder(events, "dictation_en"))

    result = asyncio.run(headless.execute_plan(plan))

    assert result.ok and result.stage == "" and result.error == ""
    assert [item.action for item in result.tasks] == [
        "ocr", "rank", "writing", "story", "story", "dictation_en", "pdf", "merge"]
    assert all(item.ok for item in result.tasks)
    assert calls == ["config", "client", "prompts", "names"]
    assert events == [
        "ocr", "rank", "writing",
        ("story_to_pdf", 10, 60, 2),
        ("make_stories", 5, 30, 1),
        "dictation_en", "pdf", "merge",
    ]


def _async_recorder(events: list[object], name: str):
    """返回一个把调用记入 events 的异步假流程。"""
    async def fake() -> list[object]:
        events.append(name)
        return []
    return fake


def test_execute_plan_stops_on_first_failure(tmp_path, monkeypatch):
    ws = tmp_path / "ws"
    (ws / "images").mkdir(parents=True)
    events: list[str] = []

    async def fake_recognize() -> str:
        events.append("ocr")
        return str(ws)

    async def fake_rank() -> list[object]:
        events.append("rank")
        raise RuntimeError("模型返回异常")

    async def fake_writing() -> None:
        events.append("writing")

    monkeypatch.setattr(headless, "recognize_images", fake_recognize)
    monkeypatch.setattr(headless, "rank_library", fake_rank)
    monkeypatch.setattr(headless, "writing_to_pdf", fake_writing)
    _patch_config(monkeypatch, str(ws))
    plan = headless.build_plan({
        "workspace": str(ws),
        "tasks": [{"action": "ocr"}, {"action": "rank"}, {"action": "writing"}],
    })

    result = asyncio.run(headless.execute_plan(plan))

    assert not result.ok and result.stage == "execute"
    assert result.error == "模型返回异常"
    assert [(item.action, item.ok) for item in result.tasks] == [
        ("ocr", True), ("rank", False)]
    assert events == ["ocr", "rank"]


def test_full_task_fails_when_recognition_produces_nothing(tmp_path, monkeypatch):
    """full 任务识别无产出时按失败处理，不继续打分与写故事。"""
    ws = tmp_path / "ws"
    (ws / "images").mkdir(parents=True)
    events: list[str] = []

    async def fake_recognize() -> None:
        events.append("ocr")
        return None

    async def fake_rank() -> list[object]:
        events.append("rank")
        return []

    monkeypatch.setattr(headless, "recognize_images", fake_recognize)
    monkeypatch.setattr(headless, "rank_library", fake_rank)
    _patch_config(monkeypatch, str(ws))
    plan = headless.build_plan({
        "workspace": str(ws),
        "tasks": [{"action": "full", "pool_num": 20, "word_num": 5}],
    })

    result = asyncio.run(headless.execute_plan(plan))

    assert not result.ok and result.stage == "execute"
    assert "识别没有产出" in result.error
    assert events == ["ocr"]


def test_execute_plan_reports_config_failure(tmp_path, monkeypatch):
    ws = tmp_path / "ws"
    (ws / "images").mkdir(parents=True)
    monkeypatch.setattr(
        headless, "check_workspace_config",
        lambda root: ConfigCheckResult(False, None, "API Key 无效", str(ws), None))
    called: list[str] = []
    monkeypatch.setattr(headless, "recognize_images",
                        _async_recorder(called, "ocr"))
    plan = headless.build_plan({"workspace": str(ws), "tasks": [{"action": "ocr"}]})

    result = asyncio.run(headless.execute_plan(plan))

    assert not result.ok and result.stage == "config"
    assert result.error == "API Key 无效"
    assert result.tasks == ()
    assert called == []


def test_execute_plan_copies_images_from_outside_source(tmp_path, monkeypatch):
    ws = tmp_path / "ws"
    ws.mkdir()
    photos = tmp_path / "photos"
    photos.mkdir()
    (photos / "page1.jpg").write_bytes(b"jpg")
    monkeypatch.setattr(
        headless, "check_workspace_config",
        lambda root: ConfigCheckResult(False, None, "跳过执行", root, None))
    plan = headless.build_plan({
        "workspace": str(ws),
        "image_source": str(photos),
        "tasks": [{"action": "ocr"}],
    })

    result = asyncio.run(headless.execute_plan(plan))

    assert result.stage == "config"
    assert (ws / "images" / "page1.jpg").is_file()
