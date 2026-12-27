# Copyright (C) 2026 Mason 朱懿
"""统一日志机制：终端级别控制、四文件全量分流、文件处理器挂载/切换与任务上下文。"""
import asyncio
import logging
from pathlib import Path

import pytest

from src.infra import log as log_mod

pytestmark = pytest.mark.unit


def _logs_dir(directory: str) -> Path:
    return Path(directory, "data", "logs")


def _read(directory: str, name: str) -> str:
    return (_logs_dir(directory) / name).read_text(encoding="utf-8")


def _read_log(directory: str) -> str:
    return _read(directory, "geh.log")


def _stream_handlers() -> list[logging.StreamHandler]:
    return [handler for handler in logging.getLogger("src").handlers
            if isinstance(handler, logging.StreamHandler)]


def test_configure_routes_ui_to_stdout_and_diagnostics_to_stderr(capsys, monkeypatch):
    monkeypatch.setenv(log_mod.LOG_LEVEL_ENV, "WARNING")
    log_mod.configure_logging()

    base = logging.getLogger("src")
    assert base.level == logging.DEBUG
    assert base.propagate is False
    handlers = _stream_handlers()
    assert len(handlers) == 2
    assert sorted(handler.level for handler in handlers) == [
        logging.INFO, logging.WARNING]

    logging.getLogger("src.flows.demo").debug("diag-debug-hidden")
    logging.getLogger("src.flows.demo").info("diag-info-hidden")
    logging.getLogger("src.flows.demo").warning("diag-warning-shown")
    log_mod.ui_log("ui-message-shown")
    captured = capsys.readouterr()
    assert captured.out.splitlines() == ["ui-message-shown"]
    assert "diag-warning-shown" in captured.err
    assert "diag-info-hidden" not in captured.err
    assert "diag-debug-hidden" not in captured.err


def test_log_level_only_controls_console_output(capsys, monkeypatch):
    """GEH_LOG_LEVEL 只决定终端诊断级别；旧的 DEBUG 开关已移除。"""
    logger = logging.getLogger("src.flows.demo")
    monkeypatch.setenv("DEBUG", "true")
    log_mod.configure_logging()
    assert sorted(h.level for h in _stream_handlers()) == [
        logging.INFO, logging.WARNING]
    logger.debug("debug-hidden-when-old-switch")
    assert "debug-hidden-when-old-switch" not in capsys.readouterr().err

    monkeypatch.setenv(log_mod.LOG_LEVEL_ENV, "DEBUG")
    log_mod.configure_logging()
    assert sorted(h.level for h in _stream_handlers()) == [
        logging.DEBUG, logging.INFO]
    logger.debug("debug-shown")
    assert "debug-shown" in capsys.readouterr().err

    monkeypatch.setenv(log_mod.LOG_LEVEL_ENV, "INFO")
    log_mod.configure_logging()
    assert sorted(h.level for h in _stream_handlers()) == [
        logging.INFO, logging.INFO]

    monkeypatch.setenv(log_mod.LOG_LEVEL_ENV, "OFF")
    log_mod.configure_logging()
    logger.warning("warning-silenced")
    log_mod.ui_log("ui-still-shown")
    captured = capsys.readouterr()
    assert "warning-silenced" not in captured.err
    assert captured.out.splitlines() == ["ui-still-shown"]

    monkeypatch.setenv(log_mod.LOG_LEVEL_ENV, "10")
    log_mod.configure_logging()
    assert sorted(h.level for h in _stream_handlers()) == [
        logging.DEBUG, logging.INFO]
    capsys.readouterr()

    monkeypatch.setenv(log_mod.LOG_LEVEL_ENV, "verbose")
    log_mod.configure_logging()
    assert sorted(h.level for h in _stream_handlers()) == [
        logging.INFO, logging.WARNING]
    err = capsys.readouterr().err
    assert log_mod.LOG_LEVEL_ENV in err and "verbose" in err

    monkeypatch.setenv(log_mod.LOG_LEVEL_ENV, "9999")
    log_mod.configure_logging()
    err = capsys.readouterr().err
    assert log_mod.LOG_LEVEL_ENV in err and "9999" in err
    assert sorted(h.level for h in _stream_handlers()) == [
        logging.INFO, logging.WARNING]


def test_files_record_everything_and_split_by_purpose(tmp_path, monkeypatch):
    monkeypatch.setenv(log_mod.LOG_LEVEL_ENV, "ERROR")
    log_mod.configure_logging()
    log_path = log_mod.attach_file_handler(str(tmp_path))
    assert log_path == str(tmp_path / "data" / "logs" / "geh.log")
    logger = logging.getLogger("src.flows.demo")
    logger.debug("debug-record")
    logger.info("info-record")
    logger.warning("warning-record")
    log_mod.ui_log("ui-record")
    with log_mod.elapsed("示例环节"):
        pass
    logger.info("手工耗时汇总", extra=log_mod.timing_extra())
    logger.error("error-record")
    logging.getLogger("src.llm.client").debug(
        "模型输入正文", extra={"channel": "model"})
    log_mod.detach_file_handler()

    logs = _logs_dir(str(tmp_path))
    assert sorted(path.name for path in logs.iterdir()) == [
        "error.log", "geh.log", "model.log", "timing.log"]

    main_text = _read(str(tmp_path), "geh.log")
    for marker in ("debug-record", "info-record", "warning-record",
                   "ui-record", "示例环节", "手工耗时汇总", "error-record"):
        assert marker in main_text
    assert "模型输入正文" not in main_text
    assert "会话开始" in main_text

    timing_text = _read(str(tmp_path), "timing.log")
    assert "示例环节" in timing_text
    assert "手工耗时汇总" in timing_text
    assert "debug-record" not in timing_text
    assert "模型输入正文" not in timing_text
    assert "会话开始" in timing_text

    error_text = _read(str(tmp_path), "error.log")
    assert "error-record" in error_text
    assert "warning-record" not in error_text
    assert "debug-record" not in error_text
    assert "会话开始" in error_text

    model_text = _read(str(tmp_path), "model.log")
    assert "模型输入正文" in model_text
    assert "debug-record" not in model_text
    assert "error-record" not in model_text
    assert "会话开始" in model_text


def test_model_records_never_reach_console(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv(log_mod.LOG_LEVEL_ENV, "DEBUG")
    log_mod.configure_logging()
    log_mod.attach_file_handler(str(tmp_path))
    logging.getLogger("src.llm.client").debug(
        "仅进模型日志", extra={"channel": "model"})
    log_mod.detach_file_handler()

    captured = capsys.readouterr()
    assert "仅进模型日志" not in captured.err
    assert "仅进模型日志" not in captured.out
    assert "仅进模型日志" in _read(str(tmp_path), "model.log")
    assert "仅进模型日志" not in _read_log(str(tmp_path))


def test_file_records_all_levels_regardless_of_console_level(tmp_path, monkeypatch):
    monkeypatch.setenv(log_mod.LOG_LEVEL_ENV, "WARNING")
    log_mod.configure_logging()
    logger = logging.getLogger("src.flows.demo")
    logger.warning("pre-attach-warning")

    log_path = log_mod.attach_file_handler(str(tmp_path))
    assert log_path == str(tmp_path / "data" / "logs" / "geh.log")
    logger.debug("debug-recorded")
    logger.info("info-recorded")
    logger.warning("after-attach-warning")
    log_mod.detach_file_handler()

    content = _read_log(str(tmp_path))
    assert "pre-attach-warning" not in content
    assert "debug-recorded" in content
    assert "info-recorded" in content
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


def test_elapsed_marks_timing_channel_and_keeps_task_prefix(tmp_path, monkeypatch):
    monkeypatch.setenv(log_mod.LOG_LEVEL_ENV, "INFO")
    log_mod.configure_logging()
    log_mod.attach_file_handler(str(tmp_path))
    with log_mod.task_context("识别 1/2"):
        with log_mod.elapsed("识别图片：a.jpg"):
            pass
    log_mod.detach_file_handler()

    timing_text = _read(str(tmp_path), "timing.log")
    assert any("识别图片：a.jpg" in line and "[识别 1/2]" in line
               for line in timing_text.splitlines())
    assert any("识别图片：a.jpg" in line for line in _read_log(str(tmp_path)).splitlines())
    assert "识别图片：a.jpg" not in _read(str(tmp_path), "error.log")
    assert "识别图片：a.jpg" not in _read(str(tmp_path), "model.log")
