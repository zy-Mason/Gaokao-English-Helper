# Copyright (C) 2026 Mason 朱懿
"""统一日志配置：全局级别、环境变量控制与轮转文件落盘。

业务模块统一用 ``logging.getLogger(__name__)`` 记录日志（logger 名称以 ``src.`` 开头），
本模块由入口调用 ``configure_logging()`` 挂载控制台处理器，工作目录确定后再调用
``attach_file_handler(workspace)`` 挂载文件处理器：
- 控制台输出到 stderr（默认 WARNING，只在终端提示异常，不重复 CLI 原有的 stdout 界面输出）；
- 日志写入 ``<workspace>/data/logs/geh.log`` 并按大小轮转；
- 环境变量：
  - ``GEH_LOG_LEVEL``：全局级别（DEBUG/INFO/WARNING/ERROR/CRITICAL/OFF，默认 INFO，
    兼容旧开关 ``DEBUG=true`` 视为 DEBUG）；
  - ``DEBUG=true``：旧开关，把控制台默认级别变为 DEBUG；未显式设置 ``GEH_LOG_LEVEL``
    时全局级别也变为 DEBUG。
"""
import logging
import logging.handlers
import os
import sys
from collections.abc import Iterator
from contextlib import contextmanager
from contextvars import ContextVar

from .paths import log_dir

__all__ = [
    "LOG_LEVEL_ENV", "attach_file_handler", "configure_logging",
    "detach_file_handler", "make_formatter", "task_context",
]

LOG_LEVEL_ENV = "GEH_LOG_LEVEL"

_FORMAT = "%(asctime)s %(levelname)-7s %(name)s%(task_prefix)s: %(message)s"
_DATE_FORMAT = "%Y-%m-%d %H:%M:%S"
_FILE_NAME = "geh.log"
_MAX_BYTES = 1_000_000
_BACKUP_COUNT = 3
_BASE_LOGGER = "src"
_LEVELS: dict[str, int] = {
    "DEBUG": logging.DEBUG,
    "INFO": logging.INFO,
    "WARNING": logging.WARNING,
    "WARN": logging.WARNING,
    "ERROR": logging.ERROR,
    "CRITICAL": logging.CRITICAL,
    "OFF": logging.CRITICAL + 1,
    "NONE": logging.CRITICAL + 1,
}
_TRUTHY = {"1", "true", "yes", "on"}

_TASK_CONTEXT: ContextVar[str] = ContextVar("geh_task_context", default="")
_LOGGER = logging.getLogger(__name__)
# 未配置时挂一个 NullHandler，标准库就不会把 WARNING 以上通过 lastResort 直接打给调用方
logging.getLogger(_BASE_LOGGER).addHandler(logging.NullHandler())

_configured = False
_file_handler: logging.handlers.RotatingFileHandler | None = None


class _TaskContextFilter(logging.Filter):
    """在日志记录创建/处理时固化当前任务上下文，避免多任务交错时串号。"""

    def filter(self, record: logging.LogRecord) -> bool:
        task = _TASK_CONTEXT.get()
        setattr(record, "task_prefix", f" [{task}]" if task else "")
        return True


_TASK_FILTER = _TaskContextFilter()


class _TaskContextFormatter(logging.Formatter):
    """在格式化阶段兼容未经过过滤器、直接交给自定义 handler 的记录。"""

    def format(self, record: logging.LogRecord) -> str:
        if not hasattr(record, "task_prefix"):
            task = _TASK_CONTEXT.get()
            setattr(record, "task_prefix", f" [{task}]" if task else "")
        return super().format(record)


def make_formatter() -> logging.Formatter:
    """返回带时间、级别、logger 名与任务上下文前缀的统一格式化器。"""
    return _TaskContextFormatter(_FORMAT, _DATE_FORMAT)


@contextmanager
def task_context(name: str) -> Iterator[None]:
    """在当前协程/线程的日志里绑定任务标识（如“识别 1/3”），并发任务互不串号。"""
    token = _TASK_CONTEXT.set(name)
    try:
        yield
    finally:
        _TASK_CONTEXT.reset(token)


def _env_flag(name: str) -> bool:
    return os.environ.get(name, "").strip().lower() in _TRUTHY


def _read_level(env_name: str, default: int, warnings: list[str]) -> int:
    """读取全局级别：支持名称或数字；非法值记告警并返回默认值。"""
    raw = os.environ.get(env_name)
    if raw is None or not raw.strip():
        return default
    text = raw.strip().upper()
    if text in _LEVELS:
        return _LEVELS[text]
    if text.isdigit():
        return int(text)
    warnings.append(f"环境变量 {env_name} 的值无效：{raw!r}，已忽略")
    return default


def configure_logging() -> None:
    """按环境变量配置项目日志（可重复调用，会重建处理器并重置级别）。"""
    global _configured, _file_handler
    base = logging.getLogger(_BASE_LOGGER)
    if _file_handler is not None:
        try:
            _file_handler.close()
        except OSError:
            pass
        _file_handler = None
    for handler in list(base.handlers):
        base.removeHandler(handler)
        if getattr(handler, "_geh_managed", False):
            try:
                handler.close()
            except OSError:
                pass

    warnings: list[str] = []
    debug_compat = _env_flag("DEBUG")
    default_global = logging.DEBUG if debug_compat else logging.INFO
    global_level = _read_level(LOG_LEVEL_ENV, default_global, warnings)
    # 控制台默认 WARNING，避免与 CLI 原有 print 文案重复刷屏；兼容旧 DEBUG=true 时保持 DEBUG
    console_level = logging.DEBUG if debug_compat else logging.WARNING

    base.setLevel(global_level)
    base.propagate = False

    console = logging.StreamHandler(sys.stderr)
    console.setLevel(console_level)
    console.setFormatter(make_formatter())
    console.addFilter(_TASK_FILTER)
    setattr(console, "_geh_managed", True)
    base.addHandler(console)
    _configured = True

    for message in warnings:
        _LOGGER.warning("日志配置：%s", message)
    _LOGGER.debug("日志已配置：全局=%s 控制台=%s",
                  logging.getLevelName(global_level),
                  logging.getLevelName(console_level))


def attach_file_handler(workspace: str) -> str | None:
    """把日志挂到工作目录下的轮转文件，返回日志路径；失败返回 None 并降级为控制台。

    已有文件处理器时先切换（旧文件关闭）。
    """
    global _file_handler
    if not _configured:
        configure_logging()
    if not workspace:
        _LOGGER.warning("未设置工作目录，暂时无法写入日志文件")
        return None
    base = logging.getLogger(_BASE_LOGGER)
    target_dir = log_dir(workspace)
    target = os.path.join(target_dir, _FILE_NAME)
    try:
        os.makedirs(target_dir, exist_ok=True)
        handler = logging.handlers.RotatingFileHandler(
            target, maxBytes=_MAX_BYTES, backupCount=_BACKUP_COUNT,
            encoding="utf-8", delay=True)
    except OSError:
        # 切换工作目录时新日志文件创建失败：关闭并摘掉旧文件 handler，避免继续写旧目录
        if _file_handler is not None:
            base.removeHandler(_file_handler)
            try:
                _file_handler.close()
            except OSError:
                pass
            _file_handler = None
        _LOGGER.warning("无法创建日志文件：%s，已降级为仅控制台输出", target,
                        exc_info=True)
        return None
    handler.setLevel(base.level)
    handler.setFormatter(make_formatter())
    handler.addFilter(_TASK_FILTER)
    setattr(handler, "_geh_managed", True)
    if _file_handler is not None:
        base.removeHandler(_file_handler)
        _file_handler.close()
    _file_handler = handler
    base.addHandler(handler)
    _LOGGER.info("日志文件已启用：%s（级别 %s）", target,
                 logging.getLevelName(handler.level))
    return target


def detach_file_handler() -> None:
    """关闭并移除当前文件日志处理器（切换目录或测试清理时使用）。"""
    global _file_handler
    if _file_handler is None:
        return
    base = logging.getLogger(_BASE_LOGGER)
    base.removeHandler(_file_handler)
    _file_handler.close()
    _file_handler = None
