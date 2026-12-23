# Copyright (C) 2026 Mason 朱懿
"""Web 运行日志白盒：main_web 的日志 handler 便于格式化界面文案与诊断日志。"""
import logging

import pytest

from src import main_web
from src.infra import log as log_mod

pytestmark = pytest.mark.integration


def _web_lines() -> list[str]:
    with main_web._LOG_LOCK:
        return [line for _, line in main_web._LOG_LINES]


def test_web_log_handler_formats_ui_and_diagnostic_records():
    log_mod.configure_logging()
    main_web._attach_web_log_handler()
    main_web._attach_web_log_handler()  # 重复调用不叠加
    base = logging.getLogger("src")
    assert sum(isinstance(handler, main_web._WebLogHandler)
               for handler in base.handlers) == 1
    handler = main_web._WEB_LOG_HANDLER
    assert handler is not None and handler.level == logging.DEBUG

    main_web._append_log("===== 页面分隔 =====")
    with log_mod.task_context("Web任务"):
        logging.getLogger("src.flows.demo").info("诊断日志消息")
    log_mod.ui_log("界面文案 %d", 1)
    log_mod.ui_log("重复文案")
    log_mod.ui_log("重复文案")
    # 畸形记录不能从 handler 逃逸出异常
    malformed = logging.LogRecord(
        "src.demo", logging.INFO, __file__, 1, "%s %s", ("only",), None)
    handler.handle(malformed)

    lines = _web_lines()
    assert lines[0] == "===== 页面分隔 ====="
    assert any("[Web任务]" in line and "诊断日志消息" in line
               and "INFO" in line and "src.flows.demo" in line
               for line in lines)
    assert "界面文案 1" in lines
    assert lines.count("重复文案") == 2


def test_ui_error_shows_message_on_console_and_traceback_on_web(capsys):
    log_mod.configure_logging()
    main_web._attach_web_log_handler()
    try:
        raise RuntimeError("boom")
    except RuntimeError as exc:
        log_mod.ui_log("执行出错：%s", exc, level=logging.ERROR, exc_info=True)

    captured = capsys.readouterr()
    assert captured.out.splitlines() == ["执行出错：boom"]
    assert "Traceback" not in captured.out
    lines = _web_lines()
    assert lines[0] == "执行出错：boom"
    assert any("RuntimeError: boom" in line for line in lines)
