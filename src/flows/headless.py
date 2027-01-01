# Copyright (C) 2026 Mason 朱懿
"""Headless 任务编排：任务 JSON 的解析与结构校验纯函数、任务路径校验、顺序执行与结果摘要。

任务 JSON 顶层固定为 workspace、source_dir（可选，统一素材来源目录）、tasks；
旧版 image_source 字段仅作 2.0 前的兼容保留。每个任务只写 action 与对应参数。
解析与结构校验不触碰文件系统，路径校验另做；执行假定工作目录与配置已由本模块准备，
入口只负责读入文件、交互确认与退出码。
"""
import asyncio
import json
import logging
import os
from dataclasses import dataclass
from typing import Any

from ..core.store import clear_scores, clear_tags
# COMPAT-2.0(legacy-images-migration): 旧版 images 探测，2.0 移除
from ..infra.compat import legacy_images_dir
from ..infra.config import check_workspace_config
from ..infra.io import copy_sources, find_images, find_sources, read_json
from ..infra.log import attach_file_handler, task_context
from ..infra.paths import json_dir, prepare_workspace, source_dir
from ..infra.pdf import md_dir_to_pdf, md_dir_to_single_pdf
from ..llm.client import configure as configure_client
from ..llm.prompts import configure_prompts, configure_story_names

from .dictation import dictation_all, dictation_zh_all
from .rank import rank_library
from .source_import import import_sources
from .story import STORY_CONCURRENCY, make_stories, story_to_pdf
from .writing_picker import writing_to_pdf

__all__ = [
    "TASK_ACTIONS", "TASK_LABELS", "ExecutionResult", "HeadlessTask", "TaskError",
    "TaskPlan", "TaskResult", "build_plan", "execute_plan", "format_plan",
    "format_summary", "read_task_json", "summary_payload", "validate_task_file",
]

_LOGGER = logging.getLogger(__name__)

# 最小动作集合：与菜单 1-11 的流程一一对应，不含配置模板与交互项
TASK_ACTIONS: tuple[str, ...] = (
    "ocr", "rank", "writing", "story", "dictation_en",
    "dictation_zh", "pdf", "merge", "clear_scores", "clear_tags",
)
TASK_LABELS: dict[str, str] = {
    "ocr": "从 data/source 建立词条库（图片 OCR + txt/md 文本整理）",
    "rank": "给词条打分",
    "writing": "整理写作表达并转 PDF",
    "story": "按分数概率写故事",
    "dictation_en": "生成英文默写版并转 PDF",
    "dictation_zh": "生成中文默写版并转 PDF",
    "pdf": "把 output/md 下所有 md 转成 PDF",
    "merge": "合并 output/md 下所有 md 并转 PDF",
    "clear_scores": "清除全部素材 json 中的分数",
    "clear_tags": "清除全部素材 json 中的标签",
}
# COMPAT-2.0(legacy-headless-image-source): 顶层旧字段 image_source，2.0 移除
_TOP_KEYS = frozenset({"workspace", "source_dir", "image_source", "tasks"})
_TASK_KEYS = frozenset({"action"})
_STORY_TASK_KEYS = frozenset({"action", "pool_num", "word_num", "count", "pdf"})
_STORY_ACTIONS = frozenset({"story"})
_STAGE_LABELS: dict[str, str] = {
    "setup": "环境准备",
    "config": "配置校验",
    "execute": "任务执行",
}


class TaskError(ValueError):
    """任务 JSON 解析、结构校验、路径校验或任务参数错误。"""


@dataclass(frozen=True)
class HeadlessTask:
    """单个任务：action 为动作名，故事类动作另带 x、y、n 与是否逐篇转 PDF。"""
    action: str
    pool_num: int | None = None
    word_num: int | None = None
    count: int = 1
    pdf: bool = False


@dataclass(frozen=True)
class TaskPlan:
    """解析后的任务计划：工作目录、可选统一素材来源与按顺序执行的任务列表。"""
    workspace: str
    source_dir: str | None
    tasks: tuple[HeadlessTask, ...]
    # COMPAT-2.0(legacy-headless-image-source): 旧版仅照片来源字段，2.0 移除
    image_source: str | None = None


@dataclass(frozen=True)
class TaskResult:
    """单个任务的执行结果：成功时为 True，失败时 error 记原因。"""
    action: str
    ok: bool
    error: str = ""


@dataclass(frozen=True)
class ExecutionResult:
    """整份计划的执行结果：stage 取 setup / config / execute / 空串，tasks 为已完成步骤。"""
    ok: bool
    stage: str
    error: str
    tasks: tuple[TaskResult, ...] = ()


def _require_absolute_path(value: object, field: str) -> str:
    """校验字段为非空字符串绝对路径并规范化，返回规范化后的路径。

        Args:
            value: 待校验的原始值。
            field: 错误信息中显示的字段名。

        Returns:
            规范化后的绝对路径；非字符串、空串或相对路径时抛 TaskError。
    """
    if not isinstance(value, str) or not value.strip():
        raise TaskError(f"{field} 必须是非空字符串路径")
    path = value.strip()
    if not os.path.isabs(path):
        raise TaskError(f"{field} 必须是绝对路径：{path}")
    return os.path.normpath(path)


def _require_positive_int(value: object, field: str) -> int:
    """校验字段为正整数（排除布尔值），返回整数值。

        Args:
            value: 待校验的原始值。
            field: 错误信息中显示的字段名。

        Returns:
            校验通过的正整数；类型不符或不为正数时抛 TaskError。
    """
    if isinstance(value, bool) or not isinstance(value, int) or value < 1:
        raise TaskError(f"{field} 必须是正整数")
    return value


def _parse_story_params(raw: dict[str, Any], label: str) -> dict[str, Any]:
    """校验 story 任务的参数，返回可直接构造 HeadlessTask 的字段字典。

        Args:
            raw: 该任务的原始字段字典。
            label: 错误信息中显示的任务标签，如“第 1 个任务（story）”。

        Returns:
            pool_num、word_num、count、pdf 四个字段的字典；字段缺失或非法时抛 TaskError。
    """
    for required in ("pool_num", "word_num"):
        if required not in raw:
            raise TaskError(f"{label} 缺数字段 {required}")
    pool_num = _require_positive_int(raw["pool_num"], f"{label} 的 pool_num")
    word_num = _require_positive_int(raw["word_num"], f"{label} 的 word_num")
    count = _require_positive_int(raw.get("count", 1), f"{label} 的 count")
    if count > STORY_CONCURRENCY:
        raise TaskError(
            f"{label} 的 count 不能超过 {STORY_CONCURRENCY}（当前 {count}）")
    pdf = raw.get("pdf", False)
    if not isinstance(pdf, bool):
        raise TaskError(f"{label} 的 pdf 必须是布尔值")
    return {"pool_num": pool_num, "word_num": word_num, "count": count, "pdf": pdf}


def _parse_task(index: int, raw: object) -> HeadlessTask:
    """校验并构造单个任务，index 为从 1 开始的任务序号。

        Args:
            index: 任务在数组中的序号（从 1 开始），用于错误提示。
            raw: 任务的原始 JSON 值。

        Returns:
            校验通过的 HeadlessTask；结构、动作或参数非法时抛 TaskError。
    """
    if not isinstance(raw, dict):
        raise TaskError(f"第 {index} 个任务必须是对象")
    action = raw.get("action")
    if not isinstance(action, str) or not action:
        raise TaskError(f"第 {index} 个任务缺少字符串字段 action")
    if action not in TASK_ACTIONS:
        raise TaskError(
            f"第 {index} 个任务存在未知 action：{action}（可用：{'、'.join(TASK_ACTIONS)}）")
    allowed = _STORY_TASK_KEYS if action in _STORY_ACTIONS else _TASK_KEYS
    unknown = sorted(set(raw) - set(allowed))
    if unknown:
        raise TaskError(f"第 {index} 个任务存在未知字段：{'、'.join(unknown)}")
    if action in _STORY_ACTIONS:
        params = _parse_story_params(raw, f"第 {index} 个任务（{action}）")
        return HeadlessTask(action=action, **params)
    return HeadlessTask(action=action)


def build_plan(raw: object) -> TaskPlan:
    """校验任务 JSON 的原始值并构造任务计划（纯函数，不触碰文件系统）。

        Args:
            raw: 任务 JSON 解析后的值。

        Returns:
            校验通过的任务计划；结构、字段类型或动作参数非法时抛 TaskError。
    """
    if not isinstance(raw, dict):
        raise TaskError("任务 JSON 顶层必须是对象")
    unknown = sorted(set(raw) - _TOP_KEYS)
    if unknown:
        raise TaskError(f"任务 JSON 存在未知字段：{'、'.join(unknown)}")
    if "workspace" not in raw:
        raise TaskError("任务 JSON 缺少字段 workspace")
    workspace = _require_absolute_path(raw["workspace"], "workspace")
    source: str | None = None
    if "source_dir" in raw and raw["source_dir"] is not None:
        source = _require_absolute_path(raw["source_dir"], "source_dir")
    legacy_source: str | None = None
    # COMPAT-2.0(legacy-headless-image-source): 旧版 image_source 字段，2.0 移除
    if "image_source" in raw and raw["image_source"] is not None:
        legacy_source = _require_absolute_path(raw["image_source"], "image_source")
    if source is not None and legacy_source is not None:
        raise TaskError("任务 JSON 的 source_dir 与 image_source 只能填写一个")
    raw_tasks = raw.get("tasks")
    if not isinstance(raw_tasks, list) or not raw_tasks:
        raise TaskError("任务 JSON 的 tasks 必须是非空数组")
    tasks = tuple(_parse_task(index, item)
                  for index, item in enumerate(raw_tasks, 1))
    return TaskPlan(workspace=workspace, source_dir=source,
                    tasks=tasks, image_source=legacy_source)


def read_task_json(task_json_path: str) -> object:
    """读取任务 JSON 文件并返回解析后的原始值。

        Args:
            task_json_path: 任务 JSON 文件路径。

        Returns:
            解析得到的 JSON 值；文件不可读或语法错误时抛 TaskError。
    """
    try:
        return read_json(task_json_path)
    except OSError as exc:
        raise TaskError(f"读取任务 JSON 失败：{task_json_path}：{exc}") from exc
    except UnicodeDecodeError as exc:
        raise TaskError(f"任务 JSON 不是有效的 UTF-8 文本：{task_json_path}：{exc}") from exc
    except json.JSONDecodeError as exc:
        raise TaskError(
            f"任务 JSON 语法错误（第 {exc.lineno} 行第 {exc.colno} 列）：{exc.msg}"
        ) from exc


def _has_dir_sources(path: str) -> bool:
    """判断目录下一层是否至少有一个受支持素材。

        Args:
            path: 待检查的素材目录路径。

        Returns:
            目录存在且含图片或 txt/md 时返回 True，否则返回 False。
    """
    try:
        return bool(find_sources(path))
    except NotADirectoryError:
        return False


def _has_workspace_source(workspace: str) -> bool:
    """判断工作目录是否已有可用素材（data/source 或待迁移的旧版 images 含素材）。

        Args:
            workspace: 工作目录绝对路径。

        Returns:
            data/source 或旧版 images 目录下含图片或 txt/md 时返回 True。
    """
    if _has_dir_sources(source_dir(workspace)):
        return True
    # COMPAT-2.0(legacy-images-migration): 旧版 images 视为已有素材目录，2.0 移除
    return _has_dir_sources(legacy_images_dir(workspace))


def _validate_explicit_source(plan: TaskPlan) -> None:
    """校验任务 JSON 显式提供的来源目录存在且含受支持素材。

        Args:
            plan: 已通过结构校验的任务计划。

        Returns:
            无返回值；来源目录缺失或没有素材时抛 TaskError。
    """
    if plan.source_dir is not None:
        if not os.path.isdir(plan.source_dir):
            raise TaskError(f"素材来源目录不存在：{plan.source_dir}")
        if not find_sources(plan.source_dir):
            raise TaskError(f"素材来源目录下没有图片或 txt/md：{plan.source_dir}")
        return
    # COMPAT-2.0(legacy-headless-image-source): 旧版仅照片来源校验，2.0 移除
    if plan.image_source is not None:
        if not os.path.isdir(plan.image_source):
            raise TaskError(f"图片来源目录不存在：{plan.image_source}")
        if not find_images(plan.image_source):
            raise TaskError(f"图片来源目录下没有图片：{plan.image_source}")


def validate_task_file(task_json_path: str, plan: TaskPlan) -> str:
    """校验任务 JSON 路径与计划涉及的文件系统前提，返回规范化后的任务 JSON 路径。

        任务 JSON 可以位于工作目录之外，只要求是绝对路径且文件存在；显式提供的
        source_dir 或旧版 image_source 同样不受工作目录限制，且始终校验其存在并含
        对应素材。未显式提供来源时，工作目录的 data/source 或旧版 images 需含素材，
        否则任务中显式含 ocr 时给出明确报错。

        Args:
            task_json_path: 任务 JSON 路径。
            plan: 已通过结构校验的任务计划。

        Returns:
            规范化后的任务 JSON 绝对路径；校验失败时抛 TaskError。
    """
    raw = task_json_path.strip()
    if not raw:
        raise TaskError("任务 JSON 路径不能为空")
    if not os.path.isabs(raw):
        raise TaskError(f"任务 JSON 必须填写绝对路径：{raw}")
    path = os.path.abspath(raw)
    if not os.path.isdir(plan.workspace):
        raise TaskError(f"工作目录不存在：{plan.workspace}")
    if not os.path.isfile(path):
        raise TaskError(f"任务 JSON 文件不存在或不是文件：{path}")
    if plan.source_dir is not None or plan.image_source is not None:
        _validate_explicit_source(plan)
    elif not _has_workspace_source(plan.workspace):
        if any(task.action == "ocr" for task in plan.tasks):
            raise TaskError(
                f"工作目录下没有可用素材（data/source 为空或不存在），"
                f"且任务 JSON 未提供 source_dir：{plan.workspace}")
    return path


def _describe_task(task: HeadlessTask) -> str:
    """生成单个任务的中文描述行，供解析结果与执行摘要展示。

        Args:
            task: 待描述的任务。

        Returns:
            包含动作名、中文说明与参数（仅故事类动作）的文本。
    """
    label = TASK_LABELS[task.action]
    if task.action not in _STORY_ACTIONS:
        return f"{task.action} —— {label}"
    pdf_text = "逐篇转 PDF" if task.pdf else "不逐篇转 PDF"
    return (f"{task.action} —— {label}"
            f"（候选词条 x={task.pool_num}，抽取词数 y={task.word_num}，"
            f"故事篇数 n={task.count}，{pdf_text}）")


def format_plan(plan: TaskPlan, task_json_path: str | None = None) -> list[str]:
    """把任务计划格式化为中文解析结果行，供 CLI 选项 13 展示（纯函数）。

        Args:
            plan: 已校验的任务计划。
            task_json_path: 可选的任务 JSON 路径，提供时作为第一行展示。

        Returns:
            逐行展示的中文文本列表。
    """
    lines: list[str] = []
    if task_json_path:
        lines.append(f"任务 JSON：{task_json_path}")
    lines.append(f"工作目录：{plan.workspace}")
    if plan.source_dir:
        lines.append(f"素材来源：{plan.source_dir}")
    # COMPAT-2.0(legacy-headless-image-source): 旧版 image_source 展示，2.0 移除
    elif plan.image_source:
        lines.append(f"素材来源：{plan.image_source}（旧版 image_source）")
    else:
        lines.append("素材来源：工作目录已有 data/source（含旧版 images 自动迁移）")
    lines.append(f"任务数量：{len(plan.tasks)}")
    for index, task in enumerate(plan.tasks, 1):
        lines.append(f"  {index}. {_describe_task(task)}")
    return lines


def _story_args(task: HeadlessTask) -> tuple[int, int, int]:
    """取出 story 任务已校验的参数三元组 (pool_num, word_num, count)。

        Args:
            task: story 动作的任务。

        Returns:
            候选词条数量、抽取词数与故事篇数三元组；参数缺失时抛 TaskError。
    """
    if task.pool_num is None or task.word_num is None:
        raise TaskError(f"{task.action} 任务缺少 pool_num 或 word_num")
    return task.pool_num, task.word_num, task.count


async def _run_task(task: HeadlessTask) -> None:
    """执行单个任务，把动作分发给对应的流程函数。

        Args:
            task: 待执行的任务。

        Returns:
            无返回值；动作非法时抛 TaskError，流程异常原样向上抛出。
    """
    action = task.action
    if action == "ocr":
        await import_sources()
    elif action == "rank":
        await rank_library()
    elif action == "writing":
        await writing_to_pdf()
    elif action == "story":
        pool_num, word_num, count = _story_args(task)
        if task.pdf:
            await story_to_pdf(word_num, pool_num, count=count)
        else:
            await make_stories(word_num, pool_num, count=count)
    elif action == "dictation_en":
        await dictation_all()
    elif action == "dictation_zh":
        await dictation_zh_all()
    elif action == "pdf":
        await asyncio.to_thread(md_dir_to_pdf)
    elif action == "merge":
        await asyncio.to_thread(md_dir_to_single_pdf)
    elif action == "clear_scores":
        clear_scores(json_dir())
    elif action == "clear_tags":
        clear_tags(json_dir())
    else:
        raise TaskError(f"未知任务动作：{action}")


async def execute_plan(plan: TaskPlan) -> ExecutionResult:
    """准备任务声明的工作目录与模型配置，再按顺序执行全部任务，失败即停并返回摘要。

        Args:
            plan: 已通过结构校验的任务计划。

        Returns:
            包含成功与否、失败阶段、错误信息与各已完成步骤结果的执行摘要。
    """
    workspace = plan.workspace
    try:
        if plan.source_dir is not None:
            copy_sources(plan.source_dir, source_dir(workspace))
        # COMPAT-2.0(legacy-headless-image-source): 旧版 image_source 只复制图片，2.0 移除
        elif plan.image_source is not None:
            copy_sources(plan.image_source, source_dir(workspace), include_text=False)
        workspace = prepare_workspace(workspace)
    except (OSError, ValueError) as exc:
        _LOGGER.error("任务工作目录准备失败：%s", exc, exc_info=True)
        return ExecutionResult(False, "setup", f"准备工作目录失败：{exc}")
    attach_file_handler(workspace)
    check = check_workspace_config(workspace)
    if not check.ok or check.settings is None:
        error = check.error or "配置校验未通过"
        _LOGGER.error("任务配置校验未通过：%s", error)
        return ExecutionResult(False, "config", error)
    settings = check.settings
    configure_client(settings.api_key, settings.base_url, settings.model)
    configure_prompts(settings.prompts)
    configure_story_names(settings.story_names)
    results: list[TaskResult] = []
    total = len(plan.tasks)
    for index, task in enumerate(plan.tasks, 1):
        with task_context(f"任务{index}{task.action}"):
            _LOGGER.info("开始执行任务 %d/%d：%s", index, total, _describe_task(task))
            try:
                await _run_task(task)
            except Exception as exc:  # 单个任务失败即停止，把失败步骤写入摘要返回
                _LOGGER.error("任务 %d/%d 失败（%s）：%s", index, total,
                              task.action, exc, exc_info=True)
                results.append(TaskResult(task.action, False, str(exc)))
                return ExecutionResult(False, "execute", str(exc), tuple(results))
            results.append(TaskResult(task.action, True))
    return ExecutionResult(True, "", "", tuple(results))


def summary_payload(result: ExecutionResult) -> dict[str, object]:
    """把执行结果转成可直接序列化为 JSON 的字典，供 headless 入口写入 stdout。

        Args:
            result: 执行结果摘要。

        Returns:
            含 ok、stage、error 与逐任务结果的字典。
    """
    return {
        "ok": result.ok,
        "stage": result.stage,
        "error": result.error,
        "tasks": [
            {"action": item.action, "ok": item.ok, "error": item.error}
            for item in result.tasks
        ],
    }


def format_summary(result: ExecutionResult) -> list[str]:
    """把执行结果格式化为中文摘要行，供 CLI 选项 13 输出。

        Args:
            result: 执行结果摘要。

        Returns:
            逐行展示的中文摘要文本列表。
    """
    done = sum(1 for item in result.tasks if item.ok)
    lines: list[str] = []
    if result.ok:
        lines.append(f"任务全部完成：共 {len(result.tasks)} 步，全部成功")
    else:
        stage = _STAGE_LABELS.get(result.stage, result.stage or "未知")
        lines.append(f"任务失败（阶段：{stage}）：{result.error}")
        lines.append(f"已执行 {len(result.tasks)} 步，成功 {done} 步")
    for index, item in enumerate(result.tasks, 1):
        status = "成功" if item.ok else f"失败：{item.error}"
        lines.append(f"  {index}. {item.action} —— {status}")
    return lines
