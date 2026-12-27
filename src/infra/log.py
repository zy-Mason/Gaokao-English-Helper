# Copyright (C) 2026 Mason 朱懿
"""统一日志配置：全量落盘（多文件分流）、终端级别控制与轮转。

诊断日志统一用 ``logging.getLogger(__name__)`` 记录（logger 名称以 ``src.`` 开头），
界面文案统一调用 ``ui_log()``（logger 名为 ``src.ui``）。本模块由入口调用
``configure_logging()`` 挂载控制台处理器，工作目录确定后再调用
``attach_file_handler(workspace)`` 挂载文件处理器：
- 终端：界面文案原样写到 stdout（INFO 及以上），诊断日志写到 stderr，级别由环境变量
  ``GEH_LOG_LEVEL`` 决定（未设默认 WARNING；显式设为 DEBUG/INFO/WARNING/ERROR/CRITICAL/OFF
  时跟随该值，OFF/NONE 只静默终端诊断）；模型全量记录不进终端；
- 文件：全部日志（DEBUG 及以上）落盘到 ``<workspace>/data/logs/``，按用途分四个轮转文件，
  不受 ``GEH_LOG_LEVEL`` 影响：
  - ``geh.log``：主运行日志（界面文案、流程节点、耗时、模型调用摘要、错误），1MB × 3；
  - ``model.log``：模型输入、回答、推理、token 用量与单次耗时（不截断），10MB × 5；
  - ``timing.log``：只记 ``elapsed()`` 产生的耗时行，1MB × 3；
  - ``error.log``：只记 ERROR 及以上记录（含堆栈），1MB × 3；
- 分流标记：模型全量记录用 ``extra={"channel": "model"}`` 标记，只进入 ``model.log``；
  耗时行由 ``elapsed()`` 标记 ``extra={"timing": True}``（手工汇总耗时行可用
  ``timing_extra()`` 取得同一标记），同时进入 ``geh.log`` 与 ``timing.log``。
"""
import logging
import logging.handlers
import os
import sys
import time
from collections.abc import Iterator
from contextlib import contextmanager
from contextvars import ContextVar

from .paths import log_dir

__all__ = [
    "LOG_LEVEL_ENV", "UI_LOGGER_NAME", "attach_file_handler", "configure_logging",
    "detach_file_handler", "elapsed", "make_formatter", "task_context",
    "timing_extra", "ui_log",
]

LOG_LEVEL_ENV = "GEH_LOG_LEVEL"
# 界面文案专用 logger：沿用独立通道，按 INFO 及以上原样输出到 stdout
UI_LOGGER_NAME = "src.ui"

_FORMAT = "%(asctime)s %(levelname)-7s %(name)s%(task_prefix)s: %(message)s"
_DATE_FORMAT = "%Y-%m-%d %H:%M:%S"
_BASE_LOGGER = "src"
_MAIN_FILE_NAME = "geh.log"
_MODEL_FILE_NAME = "model.log"
_TIMING_FILE_NAME = "timing.log"
_ERROR_FILE_NAME = "error.log"
# 主日志、耗时与错误日志共用的轮转参数（测试可通过 patch 这两个常量验证轮转）
_MAX_BYTES = 1_000_000
_BACKUP_COUNT = 3
# 模型全量记录体积大，单独放大轮转阈值
_MODEL_MAX_BYTES = 10_000_000
_MODEL_BACKUP_COUNT = 5
_MODEL_CHANNEL = "model"
_TIMING_FLAG = "timing"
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
_MIN_LEVEL = 0
_MAX_LEVEL = logging.CRITICAL + 1

_TASK_CONTEXT: ContextVar[str] = ContextVar("geh_task_context", default="")
_LOGGER = logging.getLogger(__name__)
_UI_LOGGER = logging.getLogger(UI_LOGGER_NAME)
# 放开记录下限：所有级别都能生成记录，终端只按处理器级别过滤，文件全量落盘
_UI_LOGGER.setLevel(logging.DEBUG)
# 未配置时挂一个 NullHandler，标准库就不会把 WARNING 以上通过 lastResort 直接打给调用方
logging.getLogger(_BASE_LOGGER).addHandler(logging.NullHandler())

_configured = False
_file_handlers: dict[str, logging.handlers.RotatingFileHandler] = {}


def _task_prefix() -> str:
    """返回当前任务上下文对应的日志前缀（有任务标识时为“ [标识]”，否则为空串）。

        Returns:
            可直接拼进日志格式的任务前缀字符串。
    """
    task = _TASK_CONTEXT.get()
    return f" [{task}]" if task else ""


class _TaskContextFilter(logging.Filter):
    """在日志记录创建/处理时固化当前任务上下文，避免多任务交错时串号。"""

    def filter(self, record: logging.LogRecord) -> bool:
        """把当前任务上下文固化到记录的 task_prefix 字段。

            Args:
                record: 待处理的日志记录。

            Returns:
                始终返回 True；同时写入 task_prefix。
        """
        setattr(record, "task_prefix", _task_prefix())
        return True


class _UiFilter(logging.Filter):
    """只放行界面文案（src.ui），供 stdout 处理器使用。"""

    def filter(self, record: logging.LogRecord) -> bool:
        """判定记录是否来自界面文案 logger。

            Args:
                record: 待处理的日志记录。

            Returns:
                记录来自界面文案 logger 时返回 True，否则返回 False。
        """
        return record.name == UI_LOGGER_NAME


class _NonUiFilter(logging.Filter):
    """放行终端诊断日志：排除界面文案与模型全量记录，供 stderr 处理器使用。"""

    def filter(self, record: logging.LogRecord) -> bool:
        """判定记录是否应输出到终端 stderr。

            Args:
                record: 待处理的日志记录。

            Returns:
                记录是诊断日志且不属于模型全量通道时返回 True，否则返回 False。
        """
        if record.name == UI_LOGGER_NAME:
            return False
        return getattr(record, "channel", "") != _MODEL_CHANNEL


class _ModelOnlyFilter(logging.Filter):
    """只放行模型全量记录（channel=model），供 model.log 处理器使用。"""

    def filter(self, record: logging.LogRecord) -> bool:
        """判定记录是否属于模型全量通道。

            Args:
                record: 待处理的日志记录。

            Returns:
                记录带有 channel=model 标记时返回 True，否则返回 False。
        """
        return getattr(record, "channel", "") == _MODEL_CHANNEL


class _ExcludeModelFilter(logging.Filter):
    """排除模型全量记录，供主日志处理器使用（模型正文只写 model.log）。"""

    def filter(self, record: logging.LogRecord) -> bool:
        """判定记录是否应写入主日志。

            Args:
                record: 待处理的日志记录。

            Returns:
                记录不属于模型全量通道时返回 True，否则返回 False。
        """
        return getattr(record, "channel", "") != _MODEL_CHANNEL


class _TimingOnlyFilter(logging.Filter):
    """只放行耗时记录（timing=True），供 timing.log 处理器使用。"""

    def filter(self, record: logging.LogRecord) -> bool:
        """判定记录是否为耗时行。

            Args:
                record: 待处理的日志记录。

            Returns:
                记录带有 timing=True 标记时返回 True，否则返回 False。
        """
        return bool(getattr(record, _TIMING_FLAG, False))


class _ErrorOnlyFilter(logging.Filter):
    """只放行 ERROR 及以上记录，供 error.log 处理器使用。"""

    def filter(self, record: logging.LogRecord) -> bool:
        """判定记录是否为错误及以上级别。

            Args:
                record: 待处理的日志记录。

            Returns:
                记录级别不低于 ERROR 时返回 True，否则返回 False。
        """
        return record.levelno >= logging.ERROR


class _MessageFormatter(logging.Formatter):
    """只输出消息正文：界面文案不带时间/级别前缀，也不附异常堆栈。"""

    def format(self, record: logging.LogRecord) -> str:
        """只返回消息正文。

            Args:
                record: 待格式化的日志记录。

            Returns:
                只含消息正文的字符串。
        """
        return record.getMessage()


_TASK_FILTER = _TaskContextFilter()
_UI_FILTER = _UiFilter()
_NON_UI_FILTER = _NonUiFilter()
_MODEL_FILTER = _ModelOnlyFilter()
_EXCLUDE_MODEL_FILTER = _ExcludeModelFilter()
_TIMING_FILTER = _TimingOnlyFilter()
_ERROR_FILTER = _ErrorOnlyFilter()


class _TaskContextFormatter(logging.Formatter):
    """在格式化阶段兼容未经过过滤器、直接交给自定义 handler 的记录。"""

    def format(self, record: logging.LogRecord) -> str:
        """补齐 task_prefix 后按父类格式生成完整日志字符串。

            Args:
                record: 待格式化的日志记录。

            Returns:
                带时间、级别、logger 名与任务前缀的完整日志字符串。
        """
        if not hasattr(record, "task_prefix"):
            setattr(record, "task_prefix", _task_prefix())
        return super().format(record)


def make_formatter() -> logging.Formatter:
    """返回带时间、级别、logger 名与任务上下文前缀的统一格式化器。

        Returns:
            用于诊断日志与日志文件的格式化器实例。
    """
    return _TaskContextFormatter(_FORMAT, _DATE_FORMAT)


def ui_log(message: str, *args: object, level: int = logging.INFO,
           exc_info: bool | BaseException = False) -> None:
    """记录一条界面文案：CLI 原样输出到 stdout，同时全量写入主日志文件。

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


@contextmanager
def elapsed(label: str) -> Iterator[None]:
    """记录一段流程的耗时：退出时以 INFO 写入主日志与耗时日志，正常或异常都会记录。

        Args:
            label: 耗时环节名称，如“API Key 校验”。

        Returns:
            上下文管理器，退出时记录该环节用时。
    """
    started = time.perf_counter()
    try:
        yield
    finally:
        _LOGGER.info("耗时：%s 用时 %.2f 秒", label,
                     time.perf_counter() - started,
                     extra={_TIMING_FLAG: True})


def timing_extra() -> dict[str, object]:
    """返回把一条手工汇总日志标记为耗时记录的 logging extra 参数。

        用于已有汇总耗时日志（如“批量完成……耗时 X 秒”）同时写入 ``timing.log``。

        Returns:
            可直接传给 logging 方法 extra 参数的字典。
    """
    return {_TIMING_FLAG: True}


def _read_level(env_name: str, default: int, warnings: list[str]) -> int:
    """读取终端诊断级别：支持名称或 0..CRITICAL+1 的数字，非法值记告警并回退默认值。

        Args:
            env_name: 环境变量名。
            default: 未设置、值为空或值非法时的默认终端级别。
            warnings: 收集无效值告警的列表，会被原地追加。

        Returns:
            解析出的日志级别整数；OFF/NONE 返回 CRITICAL+1 表示静默。
    """
    raw = os.environ.get(env_name)
    if raw is None or not raw.strip():
        return default
    text = raw.strip().upper()
    if text in _LEVELS:
        return _LEVELS[text]
    if text.isdigit():
        value = int(text)
        if _MIN_LEVEL <= value <= _MAX_LEVEL:
            return value
        warnings.append(
            f"环境变量 {env_name} 的值超出允许范围 0..{_MAX_LEVEL}：{raw!r}，已忽略")
        return default
    warnings.append(f"环境变量 {env_name} 的值无效：{raw!r}，已忽略")
    return default


def _close_file_handlers(base: logging.Logger) -> None:
    """关闭并移除当前挂载的全部文件处理器。

        Args:
            base: 挂载文件处理器的根 logger。

        Returns:
            无返回值；关闭并清空内部记录的文件处理器。
    """
    global _file_handlers
    for handler in _file_handlers.values():
        base.removeHandler(handler)
        try:
            handler.close()
        except OSError:
            # 重配或切换工作目录时旧处理器关闭失败不影响后续写入，忽略即可
            pass
    _file_handlers = {}


def configure_logging() -> None:
    """按环境变量配置终端日志（可重复调用，会重建处理器并重置级别）。

    ``GEH_LOG_LEVEL`` 只决定 stderr 诊断日志的终端显示级别，未设时默认 WARNING；
    所有日志都能生成，文件处理器始终全量落盘（见本模块 docstring）。

        Returns:
            无返回值，直接重建终端处理器并启用全量记录。
    """
    global _configured
    base = logging.getLogger(_BASE_LOGGER)
    _close_file_handlers(base)
    for handler in list(base.handlers):
        base.removeHandler(handler)
        if getattr(handler, "_geh_managed", False):
            try:
                handler.close()
            except OSError:
                # 重建处理器时旧处理器关闭失败不影响后续配置，忽略即可
                pass

    warnings: list[str] = []
    console_level = _read_level(LOG_LEVEL_ENV, logging.WARNING, warnings)

    # 记录下限全部放开到 DEBUG 由处理器过滤：文件始终全量，终端只受 GEH_LOG_LEVEL 控制
    base.setLevel(logging.DEBUG)
    base.propagate = False
    _UI_LOGGER.setLevel(logging.DEBUG)

    # 界面文案：原样写 stdout（与旧 print 输出一致）
    ui_console = logging.StreamHandler(sys.stdout)
    ui_console.setLevel(logging.INFO)
    ui_console.setFormatter(_MessageFormatter())
    ui_console.addFilter(_UI_FILTER)
    setattr(ui_console, "_geh_managed", True)
    base.addHandler(ui_console)

    # 诊断日志：带时间/级别/任务标识写 stderr，级别由 GEH_LOG_LEVEL 决定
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
    _LOGGER.debug("日志已配置：终端诊断=%s（文件全量）",
                  logging.getLevelName(console_level))


def _write_session_banner(handler: logging.Handler, workspace: str) -> None:
    """向单个文件处理器写入一行会话开始分隔，便于多文件复盘时对齐时间线。

        Args:
            handler: 目标文件处理器。
            workspace: 当前工作目录路径。

        Returns:
            无返回值；直接向处理器输出一行分隔记录。
    """
    record = logging.LogRecord(
        _BASE_LOGGER, logging.INFO, __file__, 0,
        "===== 会话开始：工作目录=%s =====", (workspace,), None)
    setattr(record, "task_prefix", "")
    handler.emit(record)


def _make_file_handler(path: str, max_bytes: int, backup_count: int,
                       filters: list[logging.Filter]) -> logging.handlers.RotatingFileHandler:
    """创建带统一格式、任务上下文与分流过滤器的轮转文件处理器。

        Args:
            path: 日志文件路径。
            max_bytes: 单文件轮转阈值（字节）。
            backup_count: 保留的备份份数。
            filters: 需要挂到处理器上的过滤器列表。

        Returns:
            已完成配置的 RotatingFileHandler（延迟打开文件）。
    """
    handler = logging.handlers.RotatingFileHandler(
        path, maxBytes=max_bytes, backupCount=backup_count,
        encoding="utf-8", delay=True)
    handler.setLevel(logging.DEBUG)
    handler.setFormatter(make_formatter())
    for item in filters:
        handler.addFilter(item)
    setattr(handler, "_geh_managed", True)
    return handler


def attach_file_handler(workspace: str) -> str | None:
    """把日志挂到工作目录下的四个轮转文件，返回主日志路径；失败返回 None 并降级为控制台。

        已有文件处理器时先切换（旧文件关闭）。``geh.log`` 创建失败视为整体失败；
        其余文件创建失败只告警并跳过该文件。

        Args:
            workspace: 工作目录路径，用于确定日志文件位置。

        Returns:
            启用后的主日志文件路径；主日志创建失败时返回 None 并降级为仅控制台输出。
    """
    global _file_handlers
    if not _configured:
        configure_logging()
    if not workspace:
        _LOGGER.warning("未设置工作目录，暂时无法写入日志文件")
        return None
    base = logging.getLogger(_BASE_LOGGER)
    target_dir = log_dir(workspace)
    target = os.path.join(target_dir, _MAIN_FILE_NAME)
    specs: list[tuple[str, str, int, int, list[logging.Filter]]] = [
        ("main", _MAIN_FILE_NAME, _MAX_BYTES, _BACKUP_COUNT,
         [_EXCLUDE_MODEL_FILTER, _TASK_FILTER]),
        ("model", _MODEL_FILE_NAME, _MODEL_MAX_BYTES, _MODEL_BACKUP_COUNT,
         [_MODEL_FILTER, _TASK_FILTER]),
        ("timing", _TIMING_FILE_NAME, _MAX_BYTES, _BACKUP_COUNT,
         [_TIMING_FILTER, _TASK_FILTER]),
        ("error", _ERROR_FILE_NAME, _MAX_BYTES, _BACKUP_COUNT,
         [_ERROR_FILTER, _TASK_FILTER]),
    ]
    created: dict[str, logging.handlers.RotatingFileHandler] = {}
    try:
        os.makedirs(target_dir, exist_ok=True)
    except OSError:
        # 切换工作目录时新日志目录创建失败：关闭并摘掉旧文件处理器，避免继续写旧目录
        _close_file_handlers(base)
        _LOGGER.warning("无法创建日志文件：%s，已降级为仅控制台输出", target,
                        exc_info=True)
        return None
    for key, file_name, max_bytes, backup_count, filters in specs:
        path = os.path.join(target_dir, file_name)
        try:
            handler = _make_file_handler(path, max_bytes, backup_count, filters)
        except OSError:
            if key == "main":
                for made in created.values():
                    try:
                        made.close()
                    except OSError:
                        # 主日志创建失败时清理已建好的附属文件处理器，失败可忽略
                        pass
                _close_file_handlers(base)
                _LOGGER.warning("无法创建日志文件：%s，已降级为仅控制台输出", target,
                                exc_info=True)
                return None
            _LOGGER.warning("无法创建日志文件：%s，已跳过该文件", path, exc_info=True)
            continue
        created[key] = handler
    _close_file_handlers(base)
    for key in ("main", "model", "timing", "error"):
        attached = created.get(key)
        if attached is None:
            continue
        _write_session_banner(attached, workspace)
        base.addHandler(attached)
        _file_handlers[key] = attached
    _LOGGER.info("日志文件已启用：%s（另含 %s、%s、%s）",
                 target, _MODEL_FILE_NAME, _TIMING_FILE_NAME, _ERROR_FILE_NAME)
    return target


def detach_file_handler() -> None:
    """关闭并移除当前全部文件日志处理器（切换目录或测试清理时使用）。

        Returns:
            无返回值，移除并关闭已有的文件处理器；没有文件处理器时直接返回。
    """
    if not _file_handlers:
        return
    _close_file_handlers(logging.getLogger(_BASE_LOGGER))
