# Copyright (C) 2026 Mason 朱懿
"""统一日志配置：全局级别、环境变量控制与轮转文件落盘。

诊断日志统一用 ``logging.getLogger(__name__)`` 记录（logger 名称以 ``src.`` 开头），
界面文案统一调用 ``ui_log()``（logger 名为 ``src.ui``）。本模块由入口调用
``configure_logging()`` 挂载控制台处理器，工作目录确定后再调用
``attach_file_handler(workspace)`` 挂载文件处理器：
- 控制台：界面文案原样写到 stdout，诊断日志（默认 WARNING 及以上）写到 stderr；
- 文件：日志写入 ``<workspace>/data/logs/geh.log`` 并按大小轮转；
- 环境变量：
  - ``GEH_LOG_LEVEL``：全局级别（DEBUG/INFO/WARNING/ERROR/CRITICAL/OFF，默认 INFO，
    兼容旧开关 ``DEBUG=true`` 视为 DEBUG），控制诊断日志及文件/网页的诊断输出；
  - ``DEBUG=true``：旧开关，把诊断控制台默认级别变为 DEBUG；未显式设置 ``GEH_LOG_LEVEL``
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
    "LOG_LEVEL_ENV", "UI_LOGGER_NAME", "attach_file_handler", "configure_logging",
    "detach_file_handler", "make_formatter", "task_context", "ui_log",
]

LOG_LEVEL_ENV = "GEH_LOG_LEVEL"
# 界面文案专用 logger：固定 INFO 级别，不受 GEH_LOG_LEVEL 降噪影响
UI_LOGGER_NAME = "src.ui"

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
_UI_LOGGER = logging.getLogger(UI_LOGGER_NAME)
# 界面文案像 print 一样始终生效：显式设为 INFO，避免继承全局级别后被降噪隐藏
_UI_LOGGER.setLevel(logging.INFO)
# 未配置时挂一个 NullHandler，标准库就不会把 WARNING 以上通过 lastResort 直接打给调用方
logging.getLogger(_BASE_LOGGER).addHandler(logging.NullHandler())

_configured = False
_file_handler: logging.handlers.RotatingFileHandler | None = None


class _TaskContextFilter(logging.Filter):
    """在日志记录创建/处理时固化当前任务上下文，避免多任务交错时串号。"""

    def filter(self, record: logging.LogRecord) -> bool:
        """在日志记录创建/处理时固化当前任务上下文，避免多任务交错时串号。

            Args:
                record: 待处理的日志记录。

            Returns:
                始终返回 True，同时把当前任务上下文写入记录的 task_prefix 字段。
        """
        task = _TASK_CONTEXT.get()
        setattr(record, "task_prefix", f" [{task}]" if task else "")
        return True


class _UiFilter(logging.Filter):
    """只放行界面文案（src.ui），供 stdout 处理器使用。"""

    def filter(self, record: logging.LogRecord) -> bool:
        """只放行界面文案（src.ui），供 stdout 处理器使用。

            Args:
                record: 待处理的日志记录。

            Returns:
                记录来自界面文案 logger 时返回 True，否则返回 False。
        """
        return record.name == UI_LOGGER_NAME


class _NonUiFilter(logging.Filter):
    """只放行诊断日志（非 src.ui），供 stderr 处理器使用。"""

    def filter(self, record: logging.LogRecord) -> bool:
        """只放行诊断日志（非 src.ui），供 stderr 处理器使用。

            Args:
                record: 待处理的日志记录。

            Returns:
                记录不是来自界面文案 logger 时返回 True，否则返回 False。
        """
        return record.name != UI_LOGGER_NAME


class _MessageFormatter(logging.Formatter):
    """只输出消息正文：界面文案不带时间/级别前缀，也不附异常堆栈。"""

    def format(self, record: logging.LogRecord) -> str:
        """只输出消息正文：界面文案不带时间/级别前缀，也不附异常堆栈。

            Args:
                record: 待格式化的日志记录。

            Returns:
                只含消息正文的字符串。
        """
        return record.getMessage()


_TASK_FILTER = _TaskContextFilter()
_UI_FILTER = _UiFilter()
_NON_UI_FILTER = _NonUiFilter()


class _TaskContextFormatter(logging.Formatter):
    """在格式化阶段兼容未经过过滤器、直接交给自定义 handler 的记录。"""

    def format(self, record: logging.LogRecord) -> str:
        """在格式化阶段兼容未经过过滤器、直接交给自定义 handler 的记录。

            Args:
                record: 待格式化的日志记录。

            Returns:
                补齐 task_prefix 后按父类格式生成的完整日志字符串。
        """
        if not hasattr(record, "task_prefix"):
            task = _TASK_CONTEXT.get()
            setattr(record, "task_prefix", f" [{task}]" if task else "")
        return super().format(record)


def make_formatter() -> logging.Formatter:
    """返回带时间、级别、logger 名与任务上下文前缀的统一格式化器。

        Returns:
            用于诊断日志与日志文件的格式化器实例。
    """
    return _TaskContextFormatter(_FORMAT, _DATE_FORMAT)


def ui_log(message: str, *args: object, level: int = logging.INFO,
           exc_info: bool | BaseException = False) -> None:
    """记录一条界面文案：CLI 原样输出到 stdout，Web 写入运行日志，文件保留完整格式。

        Args:
            message: 界面文案格式串或纯文本。
            args: 格式化 message 所需的位置参数。
            level: 日志级别，默认 INFO。
            exc_info: 是否附带异常信息，或传入异常对象。

        Returns:
            无返回值，直接把文案记入界面文案 logger。
    """
    _UI_LOGGER.log(level, message, *args, exc_info=exc_info)


@contextmanager
def task_context(name: str) -> Iterator[None]:
    """在当前协程/线程的日志里绑定任务标识（如“识别 1/3”），并发任务互不串号。

        Args:
            name: 要绑定的任务标识文本。

        Returns:
            上下文管理器，进入时绑定任务标识，退出时恢复原有上下文。
    """
    token = _TASK_CONTEXT.set(name)
    try:
        yield
    finally:
        _TASK_CONTEXT.reset(token)


def _env_flag(name: str) -> bool:
    """按环境变量开关的通用判定：1/true/yes/on 视为开启。

        Args:
            name: 环境变量名。

        Returns:
            环境变量值忽略首尾空白与大小写后属于真值集合时返回 True，否则返回 False。
    """
    return os.environ.get(name, "").strip().lower() in _TRUTHY


def _read_level(env_name: str, default: int, warnings: list[str]) -> int:
    """读取全局级别：支持名称或数字；非法值记告警并返回默认值。

        Args:
            env_name: 环境变量名。
            default: 未设置或值为空时的默认日志级别。
            warnings: 收集无效值告警的列表，会被原地追加。

        Returns:
            解析出的日志级别整数；值非法时记告警并返回 default。
    """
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
    """按环境变量配置项目日志（可重复调用，会重建处理器并重置级别）。

        Returns:
            无返回值，直接重建日志处理器并设置全局级别。
    """
    global _configured, _file_handler
    base = logging.getLogger(_BASE_LOGGER)
    if _file_handler is not None:
        try:
            _file_handler.close()
        except OSError:
            # 日志处理器自身关闭失败不影响后续重新配置，忽略即可
            pass
        _file_handler = None
    for handler in list(base.handlers):
        base.removeHandler(handler)
        if getattr(handler, "_geh_managed", False):
            try:
                handler.close()
            except OSError:
                # 重建处理器时旧处理器关闭失败不影响后续配置，忽略即可
                pass

    warnings: list[str] = []
    debug_compat = _env_flag("DEBUG")
    default_global = logging.DEBUG if debug_compat else logging.INFO
    global_level = _read_level(LOG_LEVEL_ENV, default_global, warnings)
    # 诊断控制台默认 WARNING，避免与界面文案重复刷屏；兼容旧 DEBUG=true 时保持 DEBUG
    console_level = logging.DEBUG if debug_compat else logging.WARNING

    base.setLevel(global_level)
    base.propagate = False
    _UI_LOGGER.setLevel(logging.INFO)

    # 界面文案：原样写 stdout（与旧 print 输出一致）
    ui_console = logging.StreamHandler(sys.stdout)
    ui_console.setLevel(logging.INFO)
    ui_console.setFormatter(_MessageFormatter())
    ui_console.addFilter(_UI_FILTER)
    setattr(ui_console, "_geh_managed", True)
    base.addHandler(ui_console)

    # 诊断日志：带时间/级别/任务标识写 stderr
    console = logging.StreamHandler(sys.stderr)
    console.setLevel(console_level)
    console.setFormatter(make_formatter())
    console.addFilter(_NON_UI_FILTER)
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

        Args:
            workspace: 工作目录路径，用于确定日志文件位置。

        Returns:
            启用后的日志文件路径；创建失败时返回 None 并降级为仅控制台输出。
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
                # 已经降级为仅控制台输出，旧处理器关闭失败不再影响业务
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
    """关闭并移除当前文件日志处理器（切换目录或测试清理时使用）。

        Returns:
            无返回值，移除并关闭已有的文件处理器；没有文件处理器时直接返回。
    """
    global _file_handler
    if _file_handler is None:
        return
    base = logging.getLogger(_BASE_LOGGER)
    base.removeHandler(_file_handler)
    _file_handler.close()
    _file_handler = None
