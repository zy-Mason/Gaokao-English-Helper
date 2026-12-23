# Copyright (C) 2026 Mason 朱懿
"""统一日志机制：级别与环境变量、控制台分流、文件处理器挂载/切换与任务上下文。"""
import asyncio
import logging
from pathlib import Path

import pytest

from src.infra import log as log_mod

pytestmark = pytest.mark.unit


def _read_log(directory: str) -> str:
    return Path(directory, "data", "logs", "geh.log").read_text(encoding="utf-8")


def _stream_handlers() -> list[logging.StreamHandler]:
    return [handler for handler in logging.getLogger("src").handlers
            if isinstance(handler, logging.StreamHandler)]


def test_configure_routes_ui_to_stdout_and_diagnostics_to_stderr(capsys, monkeypatch):
    monkeypatch.setenv(log_mod.LOG_LEVEL_ENV, "WARNING")
    log_mod.configure_logging()

    base = logging.getLogger("src")
    assert base.level == logging.WARNING
    assert base.propagate is False
    handlers = _stream_handlers()
    assert len(handlers) == 2
    assert sorted(handler.level for handler in handlers) == [
        logging.INFO, logging.WARNING]

    logging.getLogger("src.flows.demo").info("diag-info-hidden")
    logging.getLogger("src.flows.demo").warning("diag-warning-shown")
    log_mod.ui_log("ui-message-shown")
    captured = capsys.readouterr()
    assert captured.out.splitlines() == ["ui-message-shown"]
    assert "diag-warning-shown" in captured.err
    assert "diag-info-hidden" not in captured.err


def test_configure_debug_compat_numeric_and_invalid_level_warn(capsys, monkeypatch):
    monkeypatch.setenv("DEBUG", "true")
    log_mod.configure_logging()
    assert logging.getLogger("src").level == logging.DEBUG
    assert sorted(handler.level for handler in _stream_handlers()) == [
        logging.DEBUG, logging.INFO]

    # 显式 GEH_LOG_LEVEL 覆盖全局级别，但 DEBUG=true 仍让诊断控制台保持 DEBUG
    monkeypatch.setenv(log_mod.LOG_LEVEL_ENV, "INFO")
    log_mod.configure_logging()
    assert logging.getLogger("src").level == logging.INFO
    assert sorted(handler.level for handler in _stream_handlers()) == [
        logging.DEBUG, logging.INFO]
    monkeypatch.delenv(log_mod.LOG_LEVEL_ENV)

    monkeypatch.delenv("DEBUG")
    monkeypatch.setenv(log_mod.LOG_LEVEL_ENV, "10")
    log_mod.configure_logging()
    assert logging.getLogger("src").level == logging.DEBUG

    monkeypatch.setenv(log_mod.LOG_LEVEL_ENV, "verbose")
    log_mod.configure_logging()
    assert logging.getLogger("src").level == logging.INFO
    captured = capsys.readouterr()
    assert log_mod.LOG_LEVEL_ENV in captured.err and "verbose" in captured.err


def test_file_level_follows_global_and_skips_pre_attach_records(tmp_path, monkeypatch):
    monkeypatch.setenv(log_mod.LOG_LEVEL_ENV, "WARNING")
    log_mod.configure_logging()
    logger = logging.getLogger("src.flows.demo")
    logger.warning("pre-attach-warning")

    log_path = log_mod.attach_file_handler(str(tmp_path))
    assert log_path == str(tmp_path / "data" / "logs" / "geh.log")
    logger.info("info-filtered")
    logger.warning("after-attach-warning")
    log_mod.detach_file_handler()

    content = _read_log(str(tmp_path))
    assert "pre-attach-warning" not in content
    assert "info-filtered" not in content
    assert "after-attach-warning" in content


def test_attach_file_handler_handles_empty_workspace_and_io_error(tmp_path, monkeypatch):
    monkeypatch.setenv(log_mod.LOG_LEVEL_ENV, "INFO")
    log_mod.configure_logging()
    assert log_mod.attach_file_handler("") is None
    blocker = tmp_path / "data"
    blocker.write_text("not a dir", encoding="utf-8")
    assert log_mod.attach_file_handler(str(tmp_path)) is None
    log_mod.detach_file_handler()  # 未挂盘时重复调用也无害


def test_attach_file_handler_switch_failure_detaches_old_handler(tmp_path, monkeypatch):
    monkeypatch.setenv(log_mod.LOG_LEVEL_ENV, "INFO")
    log_mod.configure_logging()
    first = log_mod.attach_file_handler(str(tmp_path / "ws1"))
    assert first is not None
    logging.getLogger("src.switch").info("first-line")
    bad = tmp_path / "ws2"
    bad.mkdir()
    (bad / "data").write_text("block", encoding="utf-8")

    assert log_mod.attach_file_handler(str(bad)) is None
    logging.getLogger("src.switch").info("after-fail")
    log_mod.detach_file_handler()

    first_text = Path(first).read_text(encoding="utf-8")
    assert "first-line" in first_text
    assert "after-fail" not in first_text


def test_attach_auto_configures_and_reconfigure_detaches_file(tmp_path, monkeypatch):
    monkeypatch.setenv(log_mod.LOG_LEVEL_ENV, "INFO")
    log_path = log_mod.attach_file_handler(str(tmp_path))
    assert log_path is not None
    logger = logging.getLogger("src.switch")
    logger.info("before-reconfigure")
    log_mod.configure_logging()
    logger.info("after-reconfigure")
    log_mod.detach_file_handler()

    content = Path(log_path).read_text(encoding="utf-8")
    assert "before-reconfigure" in content
    assert "after-reconfigure" not in content


def test_attach_file_handler_switches_workspace(tmp_path, monkeypatch):
    monkeypatch.setenv(log_mod.LOG_LEVEL_ENV, "INFO")
    log_mod.configure_logging()
    first = log_mod.attach_file_handler(str(tmp_path / "ws1"))
    logging.getLogger("src.switch").info("first-ws")
    second = log_mod.attach_file_handler(str(tmp_path / "ws2"))
    logging.getLogger("src.switch").info("second-ws")
    log_mod.detach_file_handler()

    assert first is not None and second is not None and first != second
    assert "first-ws" in Path(first).read_text(encoding="utf-8")
    assert "second-ws" in Path(second).read_text(encoding="utf-8")
    assert "second-ws" not in Path(first).read_text(encoding="utf-8")


def test_task_context_prefixes_and_isolates_async_tasks(tmp_path, monkeypatch):
    monkeypatch.setenv(log_mod.LOG_LEVEL_ENV, "INFO")
    log_mod.configure_logging()
    logger = logging.getLogger("src.flows.demo")
    log_mod.attach_file_handler(str(tmp_path))

    with log_mod.task_context("早期"):
        logger.info("早期任务消息")

    async def worker(label: str) -> None:
        with log_mod.task_context(label):
            await asyncio.sleep(0.01)
            logger.info("任务消息 %s", label)

    async def run_both() -> None:
        await asyncio.gather(worker("任务A"), worker("任务B"))

    asyncio.run(run_both())
    logger.info("无任务消息")
    log_mod.detach_file_handler()

    content = _read_log(str(tmp_path))
    assert "[早期]: 早期任务消息" in content
    assert any("[任务A]" in line and "任务消息 任务A" in line
               and "[任务B]" not in line for line in content.splitlines())
    assert any("[任务B]" in line and "任务消息 任务B" in line
               and "[任务A]" not in line for line in content.splitlines())
    assert any("无任务消息" in line and "[" not in line
               for line in content.splitlines())
