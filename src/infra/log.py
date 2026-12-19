# Copyright (C) 2026 Mason 朱懿
"""统一日志配置：分层级别、环境变量控制、轮转文件落盘与函数调用追踪。

业务模块统一用 ``logging.getLogger(__name__)`` 记录日志（logger 名称以 ``src.`` 开头），
本模块只在入口调用一次 ``configure_logging()`` 统一挂载控制台与文件处理器：
- 控制台输出到 stderr（默认 WARNING，只在终端提示异常，不重复 CLI 原有的 stdout 界面输出）；
- 工作目录确定后调用 ``attach_file_handler(workspace)``，日志写入
  ``<workspace>/data/logs/geh.log`` 并按大小轮转；挂盘前的日志先缓存在内存，
  挂盘时补写，保证日志都落盘且不无限堆积；
- 环境变量：
  - ``GEH_LOG_LEVEL``：全局级别（TRACE/DEBUG/INFO/WARNING/ERROR/CRITICAL/OFF，默认 INFO，
    兼容旧开关 ``DEBUG=true`` 视为 DEBUG）；
  - ``GEH_LOG_CONSOLE_LEVEL`` / ``GEH_LOG_FILE_LEVEL``：控制台与文件各自级别；
    控制台默认 WARNING（``DEBUG=true`` 时为 DEBUG），文件默认跟随全局；
  - ``GEH_LOG_LEVEL_<LAYER>``（LAYER 为 INFRA/CORE/FLOWS/LLM/MAIN）：按层覆盖级别；
  - ``GEH_LOG_TRACE=true``：函数调用追踪模式，每个 src 下函数被调用时记一条 TRACE 日志，
    默认写入文件（控制台仍按 ``GEH_LOG_CONSOLE_LEVEL`` 过滤，可设为 TRACE 同步显示；
    Web 页面只接收 DEBUG 及以上日志，不显示 TRACE 调用记录）。
"""
import logging
import logging.handlers
import os
import re
import sys
import threading
from collections.abc import Iterator
from contextlib import contextmanager
from contextvars import ContextVar
from types import FrameType

from .paths import log_dir

__all__ = [
    "CONSOLE_LEVEL_ENV", "FILE_LEVEL_ENV", "LAYER_LEVEL_ENV_PREFIX",
    "LOG_LEVEL_ENV", "TRACE_ENV", "TRACE_LEVEL",
    "attach_file_handler", "configure_logging", "detach_file_handler",
    "disable_call_trace", "enable_call_trace", "make_formatter", "task_context",
]

LOG_LEVEL_ENV = "GEH_LOG_LEVEL"
CONSOLE_LEVEL_ENV = "GEH_LOG_CONSOLE_LEVEL"
FILE_LEVEL_ENV = "GEH_LOG_FILE_LEVEL"
LAYER_LEVEL_ENV_PREFIX = "GEH_LOG_LEVEL_"
TRACE_ENV = "GEH_LOG_TRACE"
TRACE_LEVEL = 5

_FORMAT = "%(asctime)s %(levelname)-7s %(name)s%(task_prefix)s: %(message)s"
_DATE_FORMAT = "%Y-%m-%d %H:%M:%S"
_FILE_NAME = "geh.log"
_MAX_BYTES = 1_000_000
_BACKUP_COUNT = 3
_PENDING_CAPACITY = 2000
_BASE_LOGGER = "src"
_TRACE_LOGGER_NAME = "src.call_trace"
_LAYER_LOGGERS: dict[str, tuple[str, ...]] = {
    "INFRA": ("src.infra",),
    "CORE": ("src.core",),
    "FLOWS": ("src.flows",),
    "LLM": ("src.llm",),
    "MAIN": ("src.main_cli", "src.main_web"),
}
_LEVELS: dict[str, int] = {
    "TRACE": TRACE_LEVEL,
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
# TRACE 参数摘要的脱敏规则：敏感参数名整个隐藏，其他文本里的 key: value 与 sk- 令牌也替换掉
_SENSITIVE_NAME_RE = re.compile(
    r"(?i)(^|_)(api_?key|key|token|secret|password|passwd|authorization|credential)($|_)")
_SENSITIVE_VALUE_RE = re.compile(
    r"(?i)((?:api[_-]?key|token|secret|password|passwd|authorization)['\"]?\s*[:=]\s*['\"]?)"
    r"([^'\"\s,}\]]+)")
_SECRET_TOKEN_RE = re.compile(r"sk-[A-Za-z0-9_-]{6,}")

logging.addLevelName(TRACE_LEVEL, "TRACE")
_TASK_CONTEXT: ContextVar[str] = ContextVar("geh_task_context", default="")
_LOGGER = logging.getLogger(__name__)
_TRACE_LOGGER = logging.getLogger(_TRACE_LOGGER_NAME)
# 未配置时挂一个 NullHandler，标准库就不会把 WARNING 以上通过 lastResort 直接打给调用方
logging.getLogger(_BASE_LOGGER).addHandler(logging.NullHandler())

_configured = False
_console_level = logging.INFO
_file_level = logging.INFO
_console_handler: logging.Handler | None = None
_buffer_handler: "_PendingBufferHandler | None" = None
_file_handler: logging.handlers.RotatingFileHandler | None = None

_trace_installed = False
_prev_profile: object = None
_prev_thread_profile: object = None
_thread_state = threading.local()
_SRC_ROOT_ABS = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
_SRC_ROOT_NORM = os.path.normcase(_SRC_ROOT_ABS)
_LOG_FILE_NORM = os.path.normcase(os.path.abspath(__file__))
_TRACEABLE_CACHE: dict[str, bool] = {}


class _PendingBufferHandler(logging.Handler):
    """挂盘前暂存日志记录；只保存不输出，attach_file_handler 时一次性补写到文件。"""

    def __init__(self, capacity: int = _PENDING_CAPACITY) -> None:
        super().__init__(level=TRACE_LEVEL)
        self._capacity = capacity
        self._records: list[logging.LogRecord] = []

    def emit(self, record: logging.LogRecord) -> None:
        self.acquire()
        try:
            if len(self._records) >= self._capacity:
                overflow = len(self._records) - self._capacity + 1
                del self._records[:overflow]
            self._records.append(record)
        finally:
            self.release()

    def drain(self) -> list[logging.LogRecord]:
        """取出全部暂存记录并清空缓冲。"""
        self.acquire()
        try:
            records = list(self._records)
            self._records.clear()
            return records
        finally:
            self.release()


def _env_flag(name: str) -> bool:
    return os.environ.get(name, "").strip().lower() in _TRUTHY


def _parse_level(raw: str, warnings: list[str], env_name: str) -> int | None:
    """解析级别名称或数字；非法值记录告警并返回 None 表示走默认值。"""
    text = raw.strip().upper()
    if text in _LEVELS:
        return _LEVELS[text]
    if text.isdigit():
        return int(text)
    warnings.append(f"环境变量 {env_name} 的值无效：{raw!r}，已忽略")
    return None


def _read_level(env_name: str, default: int, warnings: list[str]) -> int:
    raw = os.environ.get(env_name)
    if raw is None or not raw.strip():
        return default
    parsed = _parse_level(raw, warnings, env_name)
    return default if parsed is None else parsed


class _TaskContextFilter(logging.Filter):
    """在日志记录创建/处理时固化当前任务上下文，缓冲后补写也能保留标识。"""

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


def configure_logging() -> None:
    """按环境变量配置项目日志（可重复调用，会重建处理器并重置级别）。"""
    global _configured, _console_level, _file_level
    global _console_handler, _buffer_handler, _file_handler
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
    trace_enabled = _env_flag(TRACE_ENV)
    debug_compat = _env_flag("DEBUG")
    default_global = logging.DEBUG if debug_compat else logging.INFO
    global_level = _read_level(LOG_LEVEL_ENV, default_global, warnings)
    # 追踪日志由 src.call_trace 自身级别放行，不抬高全局 logger 级别，避免顺手打开全仓 DEBUG
    base_level = global_level
    # 默认只在文件记 INFO；控制台默认 WARNING，避免与 CLI 原有 print 文案重复刷屏，
    # 兼容旧 DEBUG=true 时控制台保持 DEBUG
    console_default = logging.DEBUG if debug_compat else logging.WARNING
    file_default = TRACE_LEVEL if trace_enabled else global_level
    console_level = _read_level(CONSOLE_LEVEL_ENV, console_default, warnings)
    file_level = _read_level(FILE_LEVEL_ENV, file_default, warnings)

    base.setLevel(base_level)
    base.propagate = False
    for layer, logger_names in _LAYER_LOGGERS.items():
        env_name = LAYER_LEVEL_ENV_PREFIX + layer
        raw = os.environ.get(env_name)
        level = logging.NOTSET
        if raw is not None and raw.strip():
            parsed = _parse_level(raw, warnings, env_name)
            level = logging.NOTSET if parsed is None else parsed
        for logger_name in logger_names:
            logging.getLogger(logger_name).setLevel(level)

    formatter = make_formatter()
    console = logging.StreamHandler(sys.stderr)
    console.setLevel(console_level)
    console.setFormatter(formatter)
    console.addFilter(_TASK_FILTER)
    setattr(console, "_geh_managed", True)
    base.addHandler(console)
    _console_handler = console
    _console_level = console_level
    _file_level = file_level

    buffer = _PendingBufferHandler()
    buffer.addFilter(_TASK_FILTER)
    setattr(buffer, "_geh_managed", True)
    base.addHandler(buffer)
    _buffer_handler = buffer
    _configured = True

    for message in warnings:
        _LOGGER.warning("日志配置：%s", message)
    _LOGGER.debug("日志已配置：全局=%s 控制台=%s 文件=%s 追踪=%s",
                  logging.getLevelName(base_level),
                  logging.getLevelName(console_level),
                  logging.getLevelName(file_level), trace_enabled)
    if trace_enabled:
        enable_call_trace()
    else:
        disable_call_trace()


def attach_file_handler(workspace: str) -> str | None:
    """把日志挂到工作目录下的轮转文件，返回日志路径；失败返回 None 并降级为控制台。

    已有文件处理器时先切换（旧文件关闭），挂盘前缓存的记录会补写到新文件。
    """
    global _buffer_handler, _file_handler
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
    handler.setLevel(_file_level)
    handler.setFormatter(make_formatter())
    handler.addFilter(_TASK_FILTER)
    setattr(handler, "_geh_managed", True)
    if _buffer_handler is not None:
        pending = _buffer_handler.drain()
        for record in pending:
            if record.levelno >= handler.level:
                handler.emit(record)
        base.removeHandler(_buffer_handler)
        _buffer_handler = None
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


def _is_traceable(filename: str) -> bool:
    """只追踪 src 下的 Python 函数，排除日志模块自身以免递归刷屏。"""
    cached = _TRACEABLE_CACHE.get(filename)
    if cached is not None:
        return cached
    normalized = os.path.normcase(os.path.abspath(filename))
    result = (normalized.startswith(_SRC_ROOT_NORM + os.sep)
              and normalized != _LOG_FILE_NORM)
    _TRACEABLE_CACHE[filename] = result
    return result


def _short_repr(value: object, limit: int = 100) -> str:
    try:
        text = repr(value)
    except Exception:
        return "<repr 失败>"
    text = text.replace("\n", "\\n")
    if len(text) > limit:
        text = text[:limit - 3] + "..."
    return text


def _redact_text(text: str) -> str:
    """把文本里的敏感字段值（含字典里的 api_key）与 sk- 令牌替换为 ***。"""
    text = _SENSITIVE_VALUE_RE.sub(r"\1***", text)
    return _SECRET_TOKEN_RE.sub("sk-***", text)


def _describe_call(frame: FrameType) -> str:
    code = frame.f_code
    try:
        relative = os.path.relpath(os.path.abspath(code.co_filename), _SRC_ROOT_ABS)
        relative = relative.replace("\\", "/")
    except ValueError:
        relative = os.path.basename(code.co_filename)
    qualname = getattr(code, "co_qualname", code.co_name)
    arg_count = code.co_argcount + code.co_kwonlyargcount
    pieces: list[str] = []
    for name in code.co_varnames[:arg_count]:
        if name in frame.f_locals:
            if _SENSITIVE_NAME_RE.search(name):
                pieces.append(f"{name}='<已脱敏>'")
            else:
                pieces.append(f"{name}={_redact_text(_short_repr(frame.f_locals[name]))}")
    return f"{relative}:{code.co_firstlineno} {qualname}({', '.join(pieces)})"


def _profile(frame: FrameType, event: str, arg: object) -> None:
    if event != "call" or not _trace_installed:
        return
    if getattr(_thread_state, "busy", False):
        return
    if not _is_traceable(frame.f_code.co_filename):
        return
    _thread_state.busy = True
    try:
        _TRACE_LOGGER.log(TRACE_LEVEL, "调用 %s", _describe_call(frame))
    except Exception:
        pass
    finally:
        _thread_state.busy = False


def enable_call_trace() -> None:
    """开启函数调用追踪模式：每个 src 下函数被调用时写一条 TRACE 日志到文件。

    TRACE 记录由 src.call_trace 自身级别放行，不改全局 logger 级别；
    控制台与 Web 页面分别按自己的处理器级别过滤。
    """
    global _trace_installed, _prev_profile, _prev_thread_profile
    if _trace_installed:
        return
    if _file_handler is not None and _file_handler.level > TRACE_LEVEL:
        _file_handler.setLevel(TRACE_LEVEL)
    _TRACE_LOGGER.setLevel(TRACE_LEVEL)
    _prev_profile = sys.getprofile()
    _prev_thread_profile = threading.getprofile()
    _trace_installed = True
    sys.setprofile(_profile)
    threading.setprofile(_profile)


def disable_call_trace() -> None:
    """关闭函数调用追踪模式并恢复之前的 profile 回调。"""
    global _trace_installed, _prev_profile, _prev_thread_profile
    if not _trace_installed:
        return
    _trace_installed = False
    sys.setprofile(_prev_profile)  # type: ignore[arg-type]
    threading.setprofile(_prev_thread_profile)  # type: ignore[arg-type]
    _prev_profile = None
    _prev_thread_profile = None
    _TRACE_LOGGER.setLevel(logging.NOTSET)
