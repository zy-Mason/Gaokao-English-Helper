# Copyright (C) 2026 Mason 朱懿
"""Web 入口：用 NiceGUI 把 flows 层的流程包装成网页界面，与 main_cli.py 共用同一套业务代码。

启动（在仓库根目录）：
    $env:DEEPSEEK_API_KEY = "sk-xxxx"
    python -m src.main_web
然后浏览器打开 http://127.0.0.1:8080 。

工作目录是进程级状态（见 infra/paths.py），所以一个服务进程同时只处理一个工作目录；
同一时间只允许一个流程在跑，避免两个流程同时改写词条 json。
"""
import asyncio
import logging
import os
import threading
import time
from collections import deque
from typing import Any, Awaitable, Callable, Literal

# 相对导入要求本文件作为 src 包的子模块导入；被当脚本直接跑时 __package__ 为空
if __package__ in {None, ""}:
    raise SystemExit("请在仓库根目录用模块方式启动：python -m src.main_web")

# 依赖预检必须在导入 nicegui 等第三方依赖之前执行，缺失时给出可读提示；
# 被测试导入时跳过，让测试夹具可以注入 stub 验证导入链而不触发检查
if __name__ == "__main__":
    from .infra.preflight import run_dependency_check
    run_dependency_check("web")

from nicegui import ui

from .core.schema import has_score
from .core.store import clear_scores, load_library
from .flows.dictation import dictation_all, dictation_zh_all
from .flows.ocr import recognize_images
from .flows.rank import rank_library
from .flows.story import STORY_CONCURRENCY, story_to_pdf
from .flows.writing_picker import writing_to_pdf
from .infra.config import (ConfigCheckResult, ConfigError, Settings,
                           check_workspace_config, create_template, guide_text)
from .infra.io import copy_images, find_images, find_latest_md
from .infra.log import (UI_LOGGER_NAME, attach_file_handler, configure_logging,
                        make_formatter, task_context, ui_log)
from .infra.paths import (ensure_in_workspace, json_dir, md_dir,
                          output_dir, pdf_dir, prepare_workspace,
                          validate_workspace, workspace_dir)
from .infra.pdf import md_dir_to_single_pdf, md_to_pdf
from .llm.client import configure as configure_client
from .llm.prompts import configure_prompts, configure_story_names

__all__ = ["LOG_MAX_LINES", "WebUI", "index"]

# 网页日志保留的行数，只影响页面显示，不影响控制台
LOG_MAX_LINES = 2000
# 网页日志：全局环形缓冲，每个页面按序号取自己还没显示过的行
_LOG_LINES: deque[tuple[int, str]] = deque(maxlen=LOG_MAX_LINES)
# 写日志的线程可能不是事件循环线程（如 to_thread 里的三方库输出），统一加锁
_LOG_LOCK = threading.Lock()
_LOG_SEQ = 0
# 正在运行的流程名，空串表示空闲；进程内同时只跑一个流程
_RUNNING = ""
_WEB_LOG_HANDLER: logging.Handler | None = None

_LOGGER = logging.getLogger(__name__)


def _append_log(line: str) -> None:
    """追加一行到网页日志环形缓冲（页面专属的流程分隔行等）。

        Args:
            line: 要追加的日志行文本。

        Returns:
            无返回值，追加到环形缓冲并递增全局序号。
    """
    global _LOG_SEQ
    with _LOG_LOCK:
        _LOG_LINES.append((_LOG_SEQ, line))
        _LOG_SEQ += 1


class _WebLogHandler(logging.Handler):
    """把 DEBUG 及以上日志写入网页环形缓冲：界面文案只显示正文，诊断日志带时间/级别/任务标识。"""

    def __init__(self) -> None:
        # 固定 DEBUG 级别：只接收 DEBUG 及以上日志，更低的记录不写入网页
        """固定 DEBUG 级别初始化网页日志处理器。

            Returns:
                无返回值，只接收 DEBUG 及以上日志记录。
        """
        super().__init__(level=logging.DEBUG)

    def emit(self, record: logging.LogRecord) -> None:
        """把日志记录写入网页环形缓冲：界面文案只显示正文，诊断日志带时间/级别/任务标识。

            Args:
                record: 待写入的日志记录。

            Returns:
                无返回值，逐行写入网页日志缓冲；写入失败时交给 handleError 处理。
        """
        try:
            if record.levelno < logging.DEBUG:
                return
            if record.name == UI_LOGGER_NAME:
                text = record.getMessage()
                if record.exc_info:
                    formatter = self.formatter or logging.Formatter()
                    text = f"{text}\n{formatter.formatException(record.exc_info)}"
            else:
                text = self.format(record)
            for line in text.splitlines() or [""]:
                if line.strip():
                    _append_log(line)
        except Exception:
            self.handleError(record)


def _attach_web_log_handler() -> None:
    """把网页日志 handler 挂到项目根 logger；重复调用不会叠加。

        Returns:
            无返回值，已挂载时直接返回。
    """
    global _WEB_LOG_HANDLER
    base = logging.getLogger("src")
    if _WEB_LOG_HANDLER is not None and _WEB_LOG_HANDLER in base.handlers:
        return
    handler = _WebLogHandler()
    handler.setFormatter(make_formatter())
    base.addHandler(handler)
    _WEB_LOG_HANDLER = handler


def _positive_int(field: ui.number, label: str) -> int | None:
    """读取一个正整数输入，不合法时提示并返回 None。

        Args:
            field: NiceGUI 的数字输入框组件。
            label: 字段中文名，用于不合法时的提示文案。

        Returns:
            解析出的正整数；输入非法或小于等于 0 时提示并返回 None。
    """
    try:
        value = int(field.value or 0)
    except (TypeError, ValueError):
        value = 0
    if value <= 0:
        ui.notify(f"{label}必须是正整数", type="warning")
        return None
    return value


def _apply_settings(settings: Settings) -> None:
    """把校验通过的配置应用到模型客户端、提示词与故事人名候选池。

        Args:
            settings: 校验通过的生效配置。

        Returns:
            无返回值，直接更新模型层与提示词层的进程级配置。
    """
    configure_client(settings.api_key, settings.base_url, settings.model)
    configure_prompts(settings.prompts)
    configure_story_names(settings.story_names)


class WebUI:
    """一个浏览器页面的视图与交互；每个标签各建一份，流程统一由 start_flow 串行执行。"""

    log: Any  # nicegui 的日志组件，在 _build_log 里赋值；先声明类型，供构建期回调引用

    def __init__(self) -> None:
        """初始化页面状态、构建视图并启动日志刷新定时器。

            Returns:
                无返回值，设置已推送日志序号、后台任务集合与定时刷新。
        """
        self._seen = 0  # 已经推送到本页面的日志序号
        self._tasks: set[asyncio.Task[None]] = set()
        self._validating = False  # 正在异步校验工作目录与配置
        self._fail_dialog: Any = None
        self._build()
        self.refresh_status()
        ui.timer(0.5, self._flush_log)

    # ---------- 视图 ----------

    def _build(self) -> None:
        """搭出页面骨架：工作目录 → 词条库 → 写故事 → 默写版 → 日志。

            Returns:
                无返回值，按顺序调用各区块构建方法并填充页面组件。
        """
        with ui.header().classes("items-center justify-between px-4"):
            ui.label("高考英语单词助手").classes("text-lg font-bold")
            self.status = ui.label("空闲").classes("text-sm opacity-80")

        with ui.column().classes("w-full max-w-5xl mx-auto gap-4 p-4"):
            self._build_workspace()
            self._build_dictionary()
            self._build_story()
            self._build_exercise()
            self._build_log()

    def _build_workspace(self) -> None:
        """构建工作目录区块：路径输入、图片来源目录输入与设置/模板按钮。

            Returns:
                无返回值，把相关输入框与标签保存到当前页面实例。
        """
        with ui.card().classes("w-full"):
            ui.label("1. 工作目录").classes("text-base font-semibold")
            ui.label("工作目录没有 images 文件夹时，填写图片来源目录，程序会把其中的图片复制进 "
                     "images；images、data、output/md、output/pdf 都会自动创建。").classes(
                "text-xs text-gray-500")
            with ui.row().classes("w-full items-end gap-2"):
                self.workspace_input = ui.input(
                    label="工作目录", placeholder=r"D:\笔记\第五单元").classes("flex-1")
                self.source_input = ui.input(
                    label="图片来源目录（工作目录没有 images 时填写）",
                    placeholder=r"D:\笔记\第五单元\照片").classes("flex-1")
                self.workspace_button = ui.button("设置", on_click=self.on_set_workspace)
                self.template_button = ui.button(
                    "生成配置文件模板", on_click=self.on_create_template).props("flat")
            self.workspace_label = ui.label("").classes("text-sm")
            self.words_label = ui.label("").classes("text-sm")
            self.output_label = ui.label("").classes("text-sm")

    def _build_dictionary(self) -> None:
        """构建词条库区块：识别、打分、清除分数与写作表达整理按钮。

            Returns:
                无返回值，在页面上添加词条库相关操作按钮。
        """
        with ui.card().classes("w-full"):
            ui.label("2. 词条库").classes("text-base font-semibold")
            with ui.row().classes("items-center gap-2"):
                ui.button("识别 images", on_click=self.on_recognize)
                ui.button("给未打分词条打分", on_click=self.on_rank)
                ui.button("清除全部分数", on_click=self.on_clear_scores).props("outline")
                ui.button("整理写作表达", on_click=self.on_writing_picker)
            ui.label("每张图片写一个同名 json，已识别过的图片跳过；打分只请求还没有分数的词条；"
                     "写作表达整理会按页打标签并落盘，再按标签生成两列对照 md 与 PDF。").classes(
                "text-xs text-gray-500")

    def _build_story(self) -> None:
        """构建写故事区块：按分数取词与按分数概率抽词两组输入与按钮。

            Returns:
                无返回值，把数量输入框保存到当前页面实例并添加写故事按钮。
        """
        with ui.card().classes("w-full"):
            ui.label("3. 写故事").classes("text-base font-semibold")
            with ui.row().classes("items-end gap-4"):
                self.word_num = ui.number(
                    "单词数量", value=20, min=1, step=1, precision=0).classes("w-32")
                self.story_count = ui.number(
                    "故事篇数", value=1, min=1, step=1, precision=0).classes("w-32")
                ui.button("写故事并转 PDF", on_click=self.on_story)
                ui.button("完整流程（识别→打分→写故事）",
                          on_click=self.on_full_pipeline).props("outline")
            ui.label(f"取分数最高的若干个词写故事；篇数大于 1 时并发生成多篇，文件名带序号；"
                     f"同时最多写 {STORY_CONCURRENCY} 篇，超过会先弹出确认。").classes(
                "text-xs text-gray-500")

            ui.separator()
            ui.label("按分数概率写故事").classes("text-sm font-semibold")
            with ui.row().classes("items-end gap-4"):
                self.pool_num = ui.number(
                    "候选词数 x", value=60, min=1, step=1, precision=0).classes("w-32")
                self.pick_num = ui.number(
                    "抽取词数 y", value=20, min=1, step=1, precision=0).classes("w-32")
                self.pool_count = ui.number(
                    "故事篇数 n", value=1, min=1, step=1, precision=0).classes("w-32")
                ui.button("抽词写故事", on_click=self.on_pool_story)
            ui.label("从分数最高的前 x 个词里按分数高低抽 y 个，分数越高越容易被抽中。").classes(
                "text-xs text-gray-500")

    def _build_exercise(self) -> None:
        """构建默写版与 PDF 区块：默写版按钮、md 路径输入与转 PDF 按钮。

            Returns:
                无返回值，把 md 路径输入框与最新故事标签保存到当前页面实例。
        """
        with ui.card().classes("w-full"):
            ui.label("4. 默写版与 PDF").classes("text-base font-semibold")
            ui.label("英文/中文默写版会为 output/md 下所有故事逐一生成并转 PDF，"
                     "同名文件会覆盖。").classes("text-xs text-gray-500")
            with ui.row().classes("items-center gap-2"):
                ui.button("英文默写版（全部故事）", on_click=self.on_dictation)
                ui.button("中文默写版（全部故事）", on_click=self.on_dictation_zh)
            ui.separator()
            with ui.row().classes("w-full items-end gap-2"):
                self.md_input = ui.input(
                    label="仅转 PDF：md 路径（留空用最新故事）").classes("flex-1")
                ui.button("填入最新故事", on_click=self.on_fill_latest).props("flat")
            self.latest_label = ui.label("").classes("text-xs text-gray-500")
            with ui.row().classes("items-center gap-2"):
                ui.button("仅转 PDF", on_click=self.on_to_pdf).props("outline")
                ui.button("合并全部 md 并转 PDF", on_click=self.on_merge_pdf).props(
                    "outline")
            ui.label("合并全部 md 会把 output/md 下所有 md 按文件名顺序拼成一份新的 "
                     "merged_ 文件并转成 PDF（历史合并产物不重复参与）。").classes(
                "text-xs text-gray-500")

    def _build_log(self) -> None:
        """构建运行日志区块：日志组件与清空显示按钮。

            Returns:
                无返回值，把日志组件赋给 self.log 供回调与定时刷新使用。
        """
        with ui.card().classes("w-full"):
            with ui.row().classes("w-full items-center justify-between"):
                ui.label("5. 运行日志").classes("text-base font-semibold")
                ui.button("清空显示", on_click=lambda: self.log.clear()).props(
                    "flat size=sm")
            self.log = ui.log(max_lines=LOG_MAX_LINES).classes(
                "w-full h-72 text-xs font-mono")

    # ---------- 状态 ----------

    def refresh_status(self) -> None:
        """刷新工作目录、词条统计与最新故事；流程结束后和页面打开时调用。

            Returns:
                无返回值，直接更新页面上的状态标签文本。
        """
        root = workspace_dir()
        self.workspace_label.text = f"当前工作目录：{root or '（未设置）'}"
        self.output_label.text = (
            f"输出目录：{output_dir()}（md：{md_dir()}，pdf：{pdf_dir()}）"
            if root else "（未设置）")
        if not root:
            self.words_label.text = "词条库：（未设置工作目录）"
            self.latest_label.text = "仅转 PDF 留空时使用最新故事：需要先设置工作目录"
            return
        directory = json_dir()
        # load_library 已把单个畸形文件降级成打印并跳过，页面不会因某个坏文件打不开
        groups = load_library(directory)
        if groups:
            items = [item for _, group in groups for item in group]
            scored = sum(1 for item in items if has_score(item))
            self.words_label.text = (
                f"词条库：{directory}（{len(groups)} 个文件，"
                f"{len(items)} 条，其中 {scored} 条已打分）")
        else:
            self.words_label.text = f"词条库：{directory}（还没有，请先识别图片）"
        latest = find_latest_md()
        self.latest_label.text = f"仅转 PDF 留空时使用最新故事：{latest or '（无，请先生成故事）'}"

    def _flush_log(self) -> None:
        """定时把新日志推给页面；按序号取，多个标签页各自维护自己的进度。

            顺带把进程级 _RUNNING 同步到本页状态：别的标签页发起流程时，
            本页也能看到“正在运行”，而不是一直显示空闲。

            Returns:
                无返回值；页面已关闭时捕获 RuntimeError 并跳过刷新。
        """
        with _LOG_LOCK:
            pending = [(seq, line) for seq, line in _LOG_LINES if seq >= self._seen]
        try:
            for seq, line in pending:
                self.log.push(line)
                self._seen = seq + 1
            status_text = f"正在运行：{_RUNNING}" if _RUNNING else "空闲"
            if self.status.text != status_text:
                self.status.text = status_text
        except RuntimeError:
            # 页面已关闭：timer 一般会随 client 销毁，这里兜底避免反复抛错刷日志
            _LOGGER.debug("页面已关闭，跳过刷新运行日志", exc_info=True)

    @staticmethod
    def _notify(message: str,
                kind: Literal["positive", "negative", "warning", "info", "ongoing"] = "info") -> None:
        """页面已关闭时 ui.notify 找不到 slot 会抛 RuntimeError，这里吞掉，避免污染服务端日志。

            Args:
                message: 要显示的提示文案。
                kind: NiceGUI 通知类型，默认 info，也可取 positive / negative / warning / ongoing。

            Returns:
                无返回值，页面已关闭时忽略提示异常。
        """
        try:
            ui.notify(message, type=kind)
        except RuntimeError:
            _LOGGER.debug("页面已关闭，忽略 ui.notify 提示：%s", message, exc_info=True)

    def _require_workspace(self) -> bool:
        """没设置工作目录时提示并返回 False；路径都相对工作目录，必须先设定。

            Returns:
                已设置工作目录时返回 True，否则提示并返回 False。
        """
        if workspace_dir():
            return True
        ui.notify("请先设置工作目录", type="warning")
        return False

    # ---------- 流程调度 ----------

    def start_flow(self, name: str, job: Callable[[], Awaitable[object]]) -> None:
        """后台执行一个流程；进程内同时只跑一个，异常只记日志，不中断服务。

            Args:
                name: 流程显示名称，用于状态栏与运行日志。
                job: 返回异步流程的协程工厂，由 _execute 在后台任务中 await。

            Returns:
                无返回值；已有流程运行时提示并返回，否则创建后台任务。
        """
        global _RUNNING
        if _RUNNING:
            ui.notify(f"「{_RUNNING}」正在运行，请等它结束", type="warning")
            return
        _RUNNING = name
        self.status.text = f"正在运行：{name}"
        # 用后台任务执行，点击立刻返回，页面在等待模型时仍可响应
        task = asyncio.create_task(self._execute(name, job))
        self._tasks.add(task)
        task.add_done_callback(self._tasks.discard)

    async def _execute(self, name: str, job: Callable[[], Awaitable[object]]) -> None:
        """在后台执行流程并统一处理日志、状态复位与异常提示。

            Args:
                name: 流程显示名称，用于日志与任务上下文。
                job: 返回异步流程的协程工厂，由本方法 await 执行。

            Returns:
                无返回值；异常只记日志并提示，完成后复位运行状态并刷新页面。
        """
        global _RUNNING
        started = time.perf_counter()
        _append_log(f"===== 开始：{name} =====")
        with task_context(name):
            _LOGGER.info("Web 流程开始：%s", name)
            try:
                await job()
            except Exception as exc:  # 单个流程失败不退出服务，只提示并记录堆栈
                ui_log("执行出错：%s", exc, level=logging.ERROR, exc_info=True)
                self._notify(f"{name}失败：{exc}", "negative")
            else:
                _LOGGER.info("Web 流程完成：%s，耗时 %.2f 秒",
                             name, time.perf_counter() - started)
                self._notify(f"{name}完成", "positive")
            finally:
                # 收尾先复位进程级状态与日志：即使页面已关闭导致 UI 更新失败，
                # 下一个流程也不会被 _RUNNING 挡住
                _RUNNING = ""
                _append_log(f"===== 结束：{name} =====")
                try:
                    self.status.text = "空闲"
                    self.refresh_status()
                except RuntimeError:
                    _LOGGER.debug("页面已关闭，跳过流程结束后的界面刷新", exc_info=True)

    # ---------- 按钮回调 ----------

    def _set_form_busy(self, busy: bool) -> None:
        """校验期间禁用工作目录相关按钮，避免重复提交。

            Args:
                busy: 为 True 时禁用设置与模板按钮，为 False 时重新启用。

            Returns:
                无返回值，直接切换按钮的可用状态。
        """
        if busy:
            self.workspace_button.disable()
            self.template_button.disable()
        else:
            self.workspace_button.enable()
            self.template_button.enable()

    async def on_set_workspace(self) -> None:
        """读取输入并异步校验工作目录、配置文件与 API Key；通过后才应用。

            Returns:
                无返回值；流程运行中或正在校验时直接返回，否则进入候选目录校验。
        """
        if _RUNNING:
            # 工作目录是进程级状态，运行中切换会让正在跑的流程把产物写到新目录
            self._notify(f"「{_RUNNING}」正在运行，结束前不能切换工作目录", "warning")
            return
        if self._validating:
            return
        path = (self.workspace_input.value or "").strip().strip('"')
        if not path:
            self._notify("请输入工作目录", "warning")
            return
        await self._validate_candidate(path)

    async def _validate_candidate(self, raw_path: str) -> None:
        """在后台线程完成目录、配置与 Key 校验，成功才设置工作目录并应用配置。

            整个校验与复制期间保持 busy（禁用按钮、拒绝重复进入）；没有 images 时先把图片
            复制到候选目录的 images，复制成功后才切换全局工作目录并应用配置，失败不留下
            半截图片或空 images 目录，也不改变当前工作目录。

            Args:
                raw_path: 用户输入的工作目录原始文本，可能带首尾空白或引号。

            Returns:
                无返回值，校验通过才设置工作目录并应用配置，失败时通过通知和日志提示。
        """
        if self._validating:
            return
        self._validating = True
        self._set_form_busy(True)
        started = time.perf_counter()
        with task_context("设置工作目录"):
            try:
                ui_log("正在校验工作目录与配置：%s", raw_path)
                source_raw = (self.source_input.value or "").strip().strip('"')

                def run_check() -> tuple[str, str, ConfigCheckResult | None, str]:
                    """在后台线程内校验候选目录并调用配置与 Key 校验。

                        Returns:
                            (工作目录绝对路径, 图片来源目录, 配置校验结果或 None, 路径错误文案) 四元组。
                    """
                    try:
                        root = validate_workspace(raw_path)
                    except NotADirectoryError as exc:
                        return "", "", None, str(exc)
                    source = ""
                    if not os.path.isdir(os.path.join(root, "images")):
                        # 没有 images 时必须给出可用的来源目录，否则不能设置工作目录
                        if not source_raw:
                            return "", "", None, (
                                "工作目录下没有 images 文件夹，请填写图片来源目录，"
                                "程序会把其中的图片复制进 images")
                        if not os.path.isdir(source_raw):
                            return "", "", None, f"图片来源目录不存在：{source_raw}"
                        if not find_images(source_raw):
                            return "", "", None, f"图片来源目录下没有图片：{source_raw}"
                        source = os.path.abspath(source_raw)
                    return root, source, check_workspace_config(root), ""

                try:
                    root, source, result, path_error = await asyncio.to_thread(run_check)
                except Exception as exc:
                    ui_log("校验出错：%s", exc, level=logging.ERROR, exc_info=True)
                    self._notify(f"校验出错：{exc}", "negative")
                    return

                if path_error:
                    ui_log("工作目录校验失败：%s", path_error, level=logging.WARNING)
                    self._notify(path_error, "negative")
                    return
                if result is None or not result.ok:
                    assert result is not None
                    ui_log("配置校验未通过：%s", result.error, level=logging.WARNING)
                    ui_log("%s", guide_text(result), level=logging.WARNING)
                    self._show_config_error(result, root)
                    return
                settings = result.settings
                if settings is None:
                    _LOGGER.warning("配置校验未通过：没有得到生效配置（%s）",
                                    raw_path)
                    return
                if _RUNNING:
                    _LOGGER.warning("工作目录切换被拒绝：「%s」正在运行（%s）",
                                    _RUNNING, root)
                    self._notify(f"「{_RUNNING}」正在运行，无法切换工作目录", "warning")
                    return
                copied: list[str] = []
                try:
                    if source:
                        # 复制图片是同步 IO，放线程里避免卡住事件循环；先复制成功再切换工作目录
                        copied = await asyncio.to_thread(
                            copy_images, source, os.path.join(root, "images"))
                    if _RUNNING:
                        # 复制期间有流程启动：不切换工作目录，避免流程写错目录
                        _LOGGER.warning("工作目录切换被拒绝：「%s」正在运行（%s）",
                                        _RUNNING, root)
                        self._notify(f"「{_RUNNING}」正在运行，无法切换工作目录", "warning")
                        return
                    applied = prepare_workspace(root)
                except OSError as exc:
                    ui_log("设置工作目录失败：%s", exc, level=logging.ERROR, exc_info=True)
                    self._notify(f"设置工作目录失败：{exc}", "negative")
                    return
                attach_file_handler(applied)
                _LOGGER.info("Web 工作目录已设置：%s（校验耗时 %.2f 秒）",
                             applied, time.perf_counter() - started)
                if source:
                    self._notify(f"已复制 {len(copied)} 张图片到 images", "positive")
                _apply_settings(settings)
                config_desc = settings.path or "未找到 geh_settings.json，使用内置配置与环境变量"
                ui_log("工作目录已设置为：%s", applied)
                ui_log("当前配置：%s", config_desc)
                self._notify("工作目录已设置，配置校验通过", "positive")
                self.refresh_status()
            finally:
                self._validating = False
                self._set_form_busy(False)

    def _show_config_error(self, result: ConfigCheckResult, root: str) -> None:
        """弹出配置校验失败提示；用户修改文件后点击“重新校验”原地重试。

            Args:
                result: 配置校验结果，用于展示失败原因与修改引导。
                root: 待校验的工作目录路径，点击“重新校验”时复用。

            Returns:
                无返回值，关闭旧失败弹窗后打开新的配置失败对话框。
        """
        if self._fail_dialog is not None:
            try:
                self._fail_dialog.close()
            except Exception:
                _LOGGER.debug("关闭旧配置失败弹窗出错", exc_info=True)
        dialog = ui.dialog()
        self._fail_dialog = dialog

        async def on_retry() -> None:
            """关闭配置失败弹窗并对原工作目录重新校验。

                Returns:
                    无返回值，重置失败弹窗引用后调用 _validate_candidate。
            """
            dialog.close()
            self._fail_dialog = None
            await self._validate_candidate(root)

        def on_cancel() -> None:
            """关闭配置失败弹窗并清除失败弹窗引用。

                Returns:
                    无返回值，仅关闭弹窗并清理引用。
            """
            dialog.close()
            self._fail_dialog = None

        with dialog, ui.card().classes("w-full max-w-xl"):
            ui.label("配置校验未通过").classes("text-base font-semibold")
            ui.label(result.error).classes("whitespace-pre-wrap")
            ui.label(guide_text(result)).classes("whitespace-pre-wrap text-sm")
            with ui.row().classes("w-full justify-end"):
                ui.button("取消", on_click=on_cancel).props("flat")
                ui.button("重新校验", on_click=on_retry)
        dialog.open()

    def on_create_template(self) -> None:
        """在当前工作目录根生成配置文件模板；已存在时拒绝覆盖。

            Returns:
                无返回值，生成结果通过日志与通知反馈，已存在时提示原因。
        """
        if not self._require_workspace():
            return
        try:
            template_path, upper = create_template(workspace_dir())
        except ConfigError as exc:
            _LOGGER.warning("生成配置文件模板失败：%s", exc)
            self._notify(str(exc), "negative")
            return
        ui_log("配置文件模板已生成：%s", template_path)
        self._notify(f"配置文件模板已生成：{template_path}", "positive")
        if upper:
            hint = (f"上层已存在配置文件 {upper}；扫描从工作目录开始命中即停，"
                    f"新建模板 {template_path} 会优先生效")
            ui_log("提示：%s", hint)
            self._notify(hint, "warning")
        ui_log("修改配置文件后，重新点击「设置」以重新读取并校验。")
        self._notify("修改配置文件后请重新点击「设置」以重新校验", "info")

    def on_recognize(self) -> None:
        """识别 images 下的图片并写入同名词条 json。

            Returns:
                无返回值，未设置工作目录时提示，否则启动识别图片流程。
        """
        if not self._require_workspace():
            return
        self.start_flow("识别图片", recognize_images)

    def on_rank(self) -> None:
        """给全部图片词条文件中未打分的词条打分并写回。

            Returns:
                无返回值，未设置工作目录时提示，否则启动打分流程。
        """
        if not self._require_workspace():
            return
        self.start_flow("打分", rank_library)

    def on_clear_scores(self) -> None:
        """清除全部图片词条文件中的分数，供重新打分。

            Returns:
                无返回值，未设置工作目录时提示，否则启动清除分数流程。
        """
        if not self._require_workspace():
            return

        async def job() -> None:
            """在后台执行清除词条库分数。

                Returns:
                    无返回值，调用 clear_scores 清除当前工作目录词条库的分数。
            """
            clear_scores(json_dir())

        self.start_flow("清除分数", job)

    def on_writing_picker(self) -> None:
        """按页给未打标签的词条打标签并生成写作表达 md 与 PDF。

            Returns:
                无返回值，未设置工作目录时提示，否则启动写作表达整理流程。
        """
        if not self._require_workspace():
            return
        self.start_flow("写作表达整理", writing_to_pdf)

    def _confirm_story_count(self, count: int, start: Callable[[], None]) -> None:
        """篇数不超过并发上限直接执行；超过时弹确认框，点“确定”才执行 start。

            超出的篇数只能排队分批生成并产生相应费用，先确认一次，避免误填几十上百篇。

            Args:
                count: 用户输入的故事篇数。
                start: 确认后要执行的流程启动回调。

            Returns:
                无返回值，不超过上限时直接调用 start，超过时弹确认对话框。
        """
        if count <= STORY_CONCURRENCY:
            start()
            return
        dialog = ui.dialog()
        with dialog, ui.card():
            ui.label(f"并发上限 {STORY_CONCURRENCY} 篇，{count} 篇会排队分批生成，并产生相应费用。")

            def confirm() -> None:
                """关闭篇数确认框并执行流程启动回调。

                    Returns:
                        无返回值，关闭确认框后调用 start。
                """
                dialog.close()
                start()

            with ui.row():
                ui.button("取消", on_click=dialog.close).props("flat")
                ui.button("确定", on_click=confirm)
        dialog.open()

    def on_story(self) -> None:
        """读取单词数量与篇数并启动写故事并转 PDF 流程。

            Returns:
                无返回值，输入不合法或篇数未确认时直接返回。
        """
        if not self._require_workspace():
            return
        word_num = _positive_int(self.word_num, "单词数量")
        count = _positive_int(self.story_count, "故事篇数")
        if word_num is None or count is None:
            return
        self._confirm_story_count(
            count, lambda: self.start_flow("写故事", lambda: story_to_pdf(word_num, count=count)))

    def on_pool_story(self) -> None:
        """读取候选词数、抽取词数与篇数并启动按分数概率抽词写故事流程。

            Returns:
                无返回值，输入不合法或篇数未确认时直接返回。
        """
        if not self._require_workspace():
            return
        pool_num = _positive_int(self.pool_num, "候选词数 x")
        word_num = _positive_int(self.pick_num, "抽取词数 y")
        count = _positive_int(self.pool_count, "故事篇数 n")
        if pool_num is None or word_num is None or count is None:
            return
        self._confirm_story_count(count, lambda: self.start_flow(
            "抽词写故事", lambda: story_to_pdf(word_num, pool_num, count=count)))

    def on_full_pipeline(self) -> None:
        """读取单词数量与篇数并启动识别→打分→写故事并转 PDF 的完整流程。

            Returns:
                无返回值，输入不合法或篇数未确认时直接返回。
        """
        if not self._require_workspace():
            return
        word_num = _positive_int(self.word_num, "单词数量")
        count = _positive_int(self.story_count, "故事篇数")
        if word_num is None or count is None:
            return

        async def job() -> None:
            # 识别没有产出时提前结束，避免拿空词条库去写故事
            """依次执行识别、打分与写故事并转 PDF；识别没有产出时提前结束。

                Returns:
                    无返回值，识别无词条时不继续打分与写故事。
            """
            if not await recognize_images():
                ui_log("识别没有产出词条，完整流程提前结束")
                return
            await rank_library()
            await story_to_pdf(word_num, count=count)

        self._confirm_story_count(count, lambda: self.start_flow("完整流程", job))

    def on_fill_latest(self) -> None:
        """把最新故事 md 路径填入仅转 PDF 的输入框。

            Returns:
                无返回值；工作目录下还没有 md 时只弹出警告提示。
        """
        latest = find_latest_md()
        if not latest:
            ui.notify("工作目录下还没有 md，请先生成故事", type="warning")
            return
        self.md_input.value = latest

    def _resolve_md(self) -> str | None:
        """读取仅转 PDF 用的 md 路径：留空时回退到最新故事，并做工作目录沙箱、扩展名与存在性校验。

            Returns:
                校验通过的 md 绝对路径；输入非法或文件不存在时提示并返回 None。
        """
        raw = (self.md_input.value or "").strip().strip('"')
        if raw:
            try:
                mdpath = ensure_in_workspace(raw, "md 路径")
            except ValueError as exc:
                ui.notify(str(exc), type="negative")
                return None
            if not mdpath.lower().endswith(".md"):
                ui.notify(f"md 路径必须是 .md 文件：{mdpath}", type="negative")
                return None
        else:
            latest = find_latest_md()
            if not latest:
                ui.notify("工作目录下还没有 md，请先生成故事", type="warning")
                return None
            mdpath = latest
        if not os.path.isfile(mdpath):
            ui.notify(f"文件不存在：{mdpath}", type="negative")
            return None
        return mdpath

    def on_dictation(self) -> None:
        """为 output/md 下所有故事生成英文默写版并转 PDF。

            Returns:
                无返回值，未设置工作目录时提示，否则启动英文默写版流程。
        """
        if not self._require_workspace():
            return
        self.start_flow("英文默写版", dictation_all)

    def on_dictation_zh(self) -> None:
        """为 output/md 下所有故事生成中文默写版并转 PDF。

            Returns:
                无返回值，未设置工作目录时提示，否则启动中文默写版流程。
        """
        if not self._require_workspace():
            return
        self.start_flow("中文默写版", dictation_zh_all)

    def on_to_pdf(self) -> None:
        """校验 md 路径并启动单个 md 转 PDF 流程。

            Returns:
                无返回值，md 路径无效时直接返回。
        """
        mdpath = self._resolve_md()
        if mdpath is None:
            return

        async def job() -> None:
            """在后台线程中把指定 md 转成 PDF。

                Returns:
                    无返回值，转换结果写入 output/pdf 并通过日志反馈。
            """
            with task_context("PDF 1/1"):
                await asyncio.to_thread(md_to_pdf, mdpath)

        self.start_flow("转 PDF", job)

    def on_merge_pdf(self) -> None:
        """启动合并 output/md 下全部 md 并转 PDF 的流程。

            Returns:
                无返回值，未设置工作目录时提示，否则启动合并转 PDF 流程。
        """
        if not self._require_workspace():
            return

        async def job() -> None:
            """在后台线程中合并全部 md 并转 PDF，无可合并文件时记录警告。

                Returns:
                    无返回值，合并产物与日志通过界面反馈。
            """
            with task_context("合并转 PDF"):
                result = await asyncio.to_thread(md_dir_to_single_pdf)
            if result is None:
                ui_log("%s 下没有可合并的 md 文件", md_dir(), level=logging.WARNING)

        self.start_flow("合并 md 转 PDF", job)


@ui.page("/")
def index() -> None:
    """每个浏览器标签进入时构建一份页面。

        Returns:
            无返回值，创建并绑定一个 WebUI 页面实例。
    """
    WebUI()


if __name__ in {"__main__", "__mp_main__"}:
    configure_logging()
    _attach_web_log_handler()
    # reload=False：入口进程持有全局日志处理器、工作目录与 AsyncOpenAI 单例，
    # 热重载会把它们放进子进程，状态与连接池都会失效
    ui.run(title="高考英语单词助手", host="127.0.0.1", port=8080,
           language="zh-CN", reload=False, show=True)
