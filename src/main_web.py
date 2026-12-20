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
import sys
import threading
import time
import traceback
from collections import deque
from typing import Any, Awaitable, Callable, Literal, TextIO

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
from .flows.dictation import dictation, dictation_zh
from .flows.ocr import recognize_images
from .flows.rank import rank_library
from .flows.story import STORY_CONCURRENCY, story_to_pdf
from .flows.writing_picker import writing_to_pdf
from .infra.config import (ConfigCheckResult, ConfigError, Settings,
                           check_workspace_config, create_template, guide_text)
from .infra.io import copy_images, find_images, find_latest_md
from .infra.log import (attach_file_handler, configure_logging,
                        make_formatter, task_context)
from .infra.paths import (ensure_in_workspace, images_dir, json_dir, md_dir,
                          output_dir, pdf_dir, prepare_workspace,
                          validate_workspace, workspace_dir)
from .infra.pdf import md_to_pdf
from .llm.client import configure as configure_client
from .llm.prompts import configure_prompts

__all__ = ["LOG_MAX_LINES", "WebUI", "index"]

# 网页日志保留的行数，只影响页面显示，不影响控制台
LOG_MAX_LINES = 2000
# 网页日志：全局环形缓冲，每个页面按序号取自己还没显示过的行
_LOG_LINES: deque[tuple[int, str]] = deque(maxlen=LOG_MAX_LINES)
# 写日志的线程可能不是事件循环线程（如 to_thread 里的三方库输出），统一加锁
_LOG_LOCK = threading.Lock()
_LOG_SEQ = 0
# 最近从 stdout 抓到的 print 行，用于避免与同名日志在网页上重复显示
_RECENT_PRINT_LINES: deque[tuple[float, str]] = deque(maxlen=200)
# 最近已写入网页的普通日志消息，用于反向抑制随后到达的重复 print 行
_RECENT_LOG_MESSAGES: deque[tuple[float, str]] = deque(maxlen=200)
_DEDUP_WINDOW_SECONDS = 2.0
# 正在运行的流程名，空串表示空闲；进程内同时只跑一个流程
_RUNNING = ""
_WEB_LOG_HANDLER: logging.Handler | None = None

_LOGGER = logging.getLogger(__name__)


def _append_log(line: str, *, from_stdout: bool = False) -> None:
    """追加一行日志；stdout 的接管见 _Tee。"""
    global _LOG_SEQ
    with _LOG_LOCK:
        _LOG_LINES.append((_LOG_SEQ, line))
        _LOG_SEQ += 1
        if from_stdout:
            _RECENT_PRINT_LINES.append((time.monotonic(), line))


def _messages_match(message: str, counterpart: str) -> bool:
    """两条消息相同，或一条只是另一条追加了耗时/说明等括号或冒号后缀时视为重复。"""
    if message == counterpart:
        return True
    for longer, shorter in ((message, counterpart), (counterpart, message)):
        if longer.startswith(shorter):
            suffix = longer[len(shorter):]
            if suffix.startswith(("（", "：", "(", " - ")):
                return True
    return False


def _consume_recent(recent: deque[tuple[float, str]], message: str) -> bool:
    """在最近窗口里消费一条匹配消息；消费制避免一条记录误伤多条后续日志。"""
    deadline = time.monotonic() - _DEDUP_WINDOW_SECONDS
    with _LOG_LOCK:
        while recent and recent[0][0] < deadline:
            recent.popleft()
        for index, (_, text) in enumerate(recent):
            if _messages_match(message, text):
                del recent[index]
                return True
        return False


def _remember_log_message(message: str) -> None:
    with _LOG_LOCK:
        _RECENT_LOG_MESSAGES.append((time.monotonic(), message))


class _Tee:
    """把 stdout 同时写到控制台和网页日志，让 flows 里的 print 也能在页面上看到。"""

    def __init__(self, original: TextIO) -> None:
        self._original = original

    def write(self, text: str) -> int:
        self._original.write(text)
        for line in text.splitlines():
            if not line.strip():
                continue
            # 日志记录先于 print 到达时（如 PDF 转换完成日志），保留带级别/耗时的日志行
            if _consume_recent(_RECENT_LOG_MESSAGES, line):
                continue
            _append_log(line, from_stdout=True)
        return len(text)

    def flush(self) -> None:
        self._original.flush()

    def __getattr__(self, name: str) -> object:
        # isatty/encoding 等交给原来的 stdout：uvicorn 配置日志时会用到
        return getattr(self._original, name)


class _WebLogHandler(logging.Handler):
    """把 DEBUG 及以上标准日志（带时间/级别/logger 名/任务标识）写入网页环形缓冲。"""

    def __init__(self) -> None:
        # 固定 DEBUG 级别：只接收 DEBUG 及以上日志，更低的记录不写入网页
        super().__init__(level=logging.DEBUG)

    def emit(self, record: logging.LogRecord) -> None:
        try:
            # 已经在页面里用 _append_log 记过完整堆栈的异常不重复输出
            if record.levelno < logging.DEBUG or record.__dict__.get("geh_skip_web"):
                return
            message = record.getMessage()
            # 与刚发生的 print 文案相同（或仅追加耗时候缀）的记录跳过
            if not record.exc_info and _consume_recent(_RECENT_PRINT_LINES, message):
                return
            text = self.format(record)
            for line in text.splitlines() or [""]:
                if line.strip():
                    _append_log(line)
            if not record.exc_info:
                _remember_log_message(message)
        except Exception:
            self.handleError(record)


def _attach_web_log_handler() -> None:
    """把网页日志 handler 挂到项目根 logger；重复调用不会叠加。"""
    global _WEB_LOG_HANDLER
    base = logging.getLogger("src")
    if _WEB_LOG_HANDLER is not None and _WEB_LOG_HANDLER in base.handlers:
        return
    handler = _WebLogHandler()
    handler.setFormatter(make_formatter())
    base.addHandler(handler)
    _WEB_LOG_HANDLER = handler


def _positive_int(field: ui.number, label: str) -> int | None:
    """读取一个正整数输入，不合法时提示并返回 None。"""
    try:
        value = int(field.value or 0)
    except (TypeError, ValueError):
        value = 0
    if value <= 0:
        ui.notify(f"{label}必须是正整数", type="warning")
        return None
    return value


def _apply_settings(settings: Settings) -> None:
    """把校验通过的配置应用到模型客户端与提示词。"""
    configure_client(settings.api_key, settings.base_url, settings.model)
    configure_prompts(settings.prompts)


class WebUI:
    """一个浏览器页面的视图与交互；每个标签各建一份，流程统一由 start_flow 串行执行。"""

    log: Any  # nicegui 的日志组件，在 _build_log 里赋值；先声明类型，供构建期回调引用

    def __init__(self) -> None:
        self._seen = 0  # 已经推送到本页面的日志序号
        self._tasks: set[asyncio.Task[None]] = set()
        self._validating = False  # 正在异步校验工作目录与配置
        self._fail_dialog: Any = None
        self._build()
        self.refresh_status()
        ui.timer(0.5, self._flush_log)

    # ---------- 视图 ----------

    def _build(self) -> None:
        """搭出页面骨架：工作目录 → 词条库 → 写故事 → 默写版 → 日志。"""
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
        with ui.card().classes("w-full"):
            ui.label("4. 默写版与 PDF").classes("text-base font-semibold")
            with ui.row().classes("w-full items-end gap-2"):
                self.md_input = ui.input(
                    label="md 路径（留空用最新故事）").classes("flex-1")
                ui.button("填入最新故事", on_click=self.on_fill_latest).props("flat")
            self.latest_label = ui.label("").classes("text-xs text-gray-500")
            with ui.row().classes("items-center gap-2"):
                ui.button("英文默写版", on_click=self.on_dictation)
                ui.button("中文默写版", on_click=self.on_dictation_zh)
                ui.button("仅转 PDF", on_click=self.on_to_pdf).props("outline")

    def _build_log(self) -> None:
        with ui.card().classes("w-full"):
            with ui.row().classes("w-full items-center justify-between"):
                ui.label("5. 运行日志").classes("text-base font-semibold")
                ui.button("清空显示", on_click=lambda: self.log.clear()).props(
                    "flat size=sm")
            self.log = ui.log(max_lines=LOG_MAX_LINES).classes(
                "w-full h-72 text-xs font-mono")

    # ---------- 状态 ----------

    def refresh_status(self) -> None:
        """刷新工作目录、词条统计与最新故事；流程结束后和页面打开时调用。"""
        root = workspace_dir()
        self.workspace_label.text = f"当前工作目录：{root or '（未设置）'}"
        self.output_label.text = (
            f"输出目录：{output_dir()}（md：{md_dir()}，pdf：{pdf_dir()}）"
            if root else "（未设置）")
        if not root:
            self.words_label.text = "词条库：（未设置工作目录）"
            self.latest_label.text = "留空时使用最新故事：需要先设置工作目录"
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
        self.latest_label.text = f"留空时使用最新故事：{latest or '（无，请先生成故事）'}"

    def _flush_log(self) -> None:
        """定时把新日志推给页面；按序号取，多个标签页各自维护自己的进度。

        顺带把进程级 _RUNNING 同步到本页状态：别的标签页发起流程时，
        本页也能看到“正在运行”，而不是一直显示空闲。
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
        """页面已关闭时 ui.notify 找不到 slot 会抛 RuntimeError，这里吞掉，避免污染服务端日志。"""
        try:
            ui.notify(message, type=kind)
        except RuntimeError:
            _LOGGER.debug("页面已关闭，忽略 ui.notify 提示：%s", message, exc_info=True)

    def _require_workspace(self) -> bool:
        """没设置工作目录时提示并返回 False；路径都相对工作目录，必须先设定。"""
        if workspace_dir():
            return True
        ui.notify("请先设置工作目录", type="warning")
        return False

    # ---------- 流程调度 ----------

    def start_flow(self, name: str, job: Callable[[], Awaitable[object]]) -> None:
        """后台执行一个流程；进程内同时只跑一个，异常只记日志，不中断服务。"""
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
        global _RUNNING
        started = time.perf_counter()
        _append_log(f"===== 开始：{name} =====")
        with task_context(name):
            _LOGGER.info("Web 流程开始：%s", name)
            try:
                await job()
            except Exception as exc:  # 单个流程失败不退出服务，只提示并记录堆栈
                elapsed = time.perf_counter() - started
                _append_log(f"执行出错：{exc}")
                _append_log(traceback.format_exc())
                _LOGGER.exception("Web 流程失败：%s：%s，耗时 %.2f 秒",
                                  name, exc, elapsed, extra={"geh_skip_web": True})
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
        """校验期间禁用工作目录相关按钮，避免重复提交。"""
        if busy:
            self.workspace_button.disable()
            self.template_button.disable()
        else:
            self.workspace_button.enable()
            self.template_button.enable()

    async def on_set_workspace(self) -> None:
        """读取输入并异步校验工作目录、配置文件与 API Key；通过后才应用。"""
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
        """
        if self._validating:
            return
        self._validating = True
        self._set_form_busy(True)
        started = time.perf_counter()
        with task_context("设置工作目录"):
            try:
                _append_log(f"正在校验工作目录与配置：{raw_path}")
                _LOGGER.info("正在校验工作目录与配置：%s", raw_path,
                             extra={"geh_skip_web": True})
                source_raw = (self.source_input.value or "").strip().strip('"')

                def run_check() -> tuple[str, str, ConfigCheckResult | None, str]:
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
                    _append_log(f"校验出错：{exc}")
                    _LOGGER.exception("校验工作目录与配置出错：%s", raw_path)
                    self._notify(f"校验出错：{exc}", "negative")
                    return

                if path_error:
                    _append_log(f"工作目录校验失败：{path_error}")
                    _LOGGER.warning(
                        "工作目录校验失败：%s（%s）", path_error, raw_path,
                        extra={"geh_skip_web": True})
                    self._notify(path_error, "negative")
                    return
                if result is None or not result.ok:
                    assert result is not None
                    _append_log(f"配置校验未通过：{result.error}")
                    _append_log(guide_text(result))
                    _LOGGER.warning(
                        "配置校验未通过：%s（%s）", result.error, raw_path,
                        extra={"geh_skip_web": True})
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
                    _append_log(f"设置工作目录失败：{exc}")
                    _LOGGER.error("设置工作目录失败：%s（%s）", exc, root,
                                  exc_info=True, extra={"geh_skip_web": True})
                    self._notify(f"设置工作目录失败：{exc}", "negative")
                    return
                attach_file_handler(applied)
                _LOGGER.info("Web 工作目录已设置：%s（校验耗时 %.2f 秒）",
                             applied, time.perf_counter() - started)
                if source:
                    _append_log(f"已从 {source} 复制 {len(copied)} 张图片到：{images_dir()}")
                    self._notify(f"已复制 {len(copied)} 张图片到 images", "positive")
                _apply_settings(settings)
                config_desc = settings.path or "未找到 geh_settings.json，使用内置配置与环境变量"
                _append_log(f"工作目录已设置为：{applied}")
                _append_log(f"当前配置：{config_desc}")
                self._notify("工作目录已设置，配置校验通过", "positive")
                self.refresh_status()
            finally:
                self._validating = False
                self._set_form_busy(False)

    def _show_config_error(self, result: ConfigCheckResult, root: str) -> None:
        """弹出配置校验失败提示；用户修改文件后点击“重新校验”原地重试。"""
        if self._fail_dialog is not None:
            try:
                self._fail_dialog.close()
            except Exception:
                _LOGGER.debug("关闭旧配置失败弹窗出错", exc_info=True)
        dialog = ui.dialog()
        self._fail_dialog = dialog

        async def on_retry() -> None:
            dialog.close()
            self._fail_dialog = None
            await self._validate_candidate(root)

        def on_cancel() -> None:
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
        """在当前工作目录根生成配置文件模板；已存在时拒绝覆盖。"""
        if not self._require_workspace():
            return
        try:
            template_path, upper = create_template(workspace_dir())
        except ConfigError as exc:
            _LOGGER.warning("生成配置文件模板失败：%s", exc)
            self._notify(str(exc), "negative")
            return
        _append_log(f"配置文件模板已生成：{template_path}")
        self._notify(f"配置文件模板已生成：{template_path}", "positive")
        if upper:
            hint = (f"上层已存在配置文件 {upper}；扫描从工作目录开始命中即停，"
                    f"新建模板 {template_path} 会优先生效")
            _append_log(f"提示：{hint}")
            self._notify(hint, "warning")
        _append_log("修改配置文件后，重新点击「设置」以重新读取并校验。")
        self._notify("修改配置文件后请重新点击「设置」以重新校验", "info")

    def on_recognize(self) -> None:
        if not self._require_workspace():
            return
        self.start_flow("识别图片", recognize_images)

    def on_rank(self) -> None:
        if not self._require_workspace():
            return
        self.start_flow("打分", rank_library)

    def on_clear_scores(self) -> None:
        if not self._require_workspace():
            return

        async def job() -> None:
            clear_scores(json_dir())

        self.start_flow("清除分数", job)

    def on_writing_picker(self) -> None:
        if not self._require_workspace():
            return
        self.start_flow("写作表达整理", writing_to_pdf)

    def _confirm_story_count(self, count: int, start: Callable[[], None]) -> None:
        """篇数不超过并发上限直接执行；超过时弹确认框，点“确定”才执行 start。

        超出的篇数只能排队分批生成并产生相应费用，先确认一次，避免误填几十上百篇。
        """
        if count <= STORY_CONCURRENCY:
            start()
            return
        dialog = ui.dialog()
        with dialog, ui.card():
            ui.label(f"并发上限 {STORY_CONCURRENCY} 篇，{count} 篇会排队分批生成，并产生相应费用。")

            def confirm() -> None:
                dialog.close()
                start()

            with ui.row():
                ui.button("取消", on_click=dialog.close).props("flat")
                ui.button("确定", on_click=confirm)
        dialog.open()

    def on_story(self) -> None:
        if not self._require_workspace():
            return
        word_num = _positive_int(self.word_num, "单词数量")
        count = _positive_int(self.story_count, "故事篇数")
        if word_num is None or count is None:
            return
        self._confirm_story_count(
            count, lambda: self.start_flow("写故事", lambda: story_to_pdf(word_num, count=count)))

    def on_pool_story(self) -> None:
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
        if not self._require_workspace():
            return
        word_num = _positive_int(self.word_num, "单词数量")
        count = _positive_int(self.story_count, "故事篇数")
        if word_num is None or count is None:
            return

        async def job() -> None:
            # 识别没有产出时提前结束，避免拿空词条库去写故事
            if not await recognize_images():
                print("识别没有产出词条，完整流程提前结束")
                return
            await rank_library()
            await story_to_pdf(word_num, count=count)

        self._confirm_story_count(count, lambda: self.start_flow("完整流程", job))

    def on_fill_latest(self) -> None:
        latest = find_latest_md()
        if not latest:
            ui.notify("工作目录下还没有 md，请先生成故事", type="warning")
            return
        self.md_input.value = latest

    def _resolve_md(self) -> str | None:
        """读取 md 路径：留空时回退到最新故事，并做工作目录沙箱、扩展名与存在性校验。"""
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
        mdpath = self._resolve_md()
        if mdpath is None:
            return

        async def job() -> None:
            # dictation 只读写本地 md、很快；PDF 转换慢，放进线程避免卡住事件循环
            new_mdpath = dictation(mdpath)
            with task_context("PDF 1/1"):
                pdfpath = await asyncio.to_thread(md_to_pdf, new_mdpath)
            print(f"PDF 已生成：{pdfpath}")

        self.start_flow("英文默写版", job)

    def on_dictation_zh(self) -> None:
        mdpath = self._resolve_md()
        if mdpath is None:
            return
        self.start_flow("中文默写版", lambda: dictation_zh(mdpath))

    def on_to_pdf(self) -> None:
        mdpath = self._resolve_md()
        if mdpath is None:
            return

        async def job() -> None:
            with task_context("PDF 1/1"):
                pdfpath = await asyncio.to_thread(md_to_pdf, mdpath)
            print(f"PDF 已生成：{pdfpath}")

        self.start_flow("转 PDF", job)


@ui.page("/")
def index() -> None:
    """每个浏览器标签进入时构建一份页面。"""
    WebUI()


if __name__ in {"__main__", "__mp_main__"}:
    configure_logging()
    _attach_web_log_handler()
    # 接管 stdout，让 flows 里的 print 同步显示到网页日志
    sys.stdout = _Tee(sys.stdout)
    ui.run(title="高考英语单词助手", host="127.0.0.1", port=8080,
           language="zh-CN", reload=False, show=True)
