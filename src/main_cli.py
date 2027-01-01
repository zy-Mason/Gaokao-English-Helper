# Copyright (C) 2026 Mason 朱懿
"""命令行入口：菜单交互，把输入校验后交给 flows 层的流程，单流程出错只提示不退出。"""
import asyncio
import logging
import os

__all__ = [
    "CHOICES", "MENU", "ask_workspace",
    "create_config_template", "interact", "read_choice", "run_choice",
    "run_full_pipeline", "run_headless_option",
]

# 相对导入要求本文件作为 src 包的子模块导入；被当脚本直接跑时 __package__ 为空
if __package__ in {None, ""}:
    raise SystemExit("请在仓库根目录用模块方式启动：python -m src.main_cli")

# 依赖预检必须在业务导入之前执行：业务模块顶层会导入 openai，依赖缺失时那里只会抛
# 原始 ImportError；只在作为入口运行时执行，被测试导入时不触发
if __name__ == "__main__":
    from .infra.preflight import run_dependency_check
    run_dependency_check()

from .core.store import clear_scores, clear_tags
from .flows.dictation import dictation_all, dictation_zh_all
from .flows.headless import (TaskError, build_plan, execute_plan, format_plan,
                             format_summary, read_task_json, validate_task_file)
from .flows.rank import rank_library
from .flows.source_import import import_sources
from .flows.story import STORY_CONCURRENCY, make_stories, story_to_pdf
from .flows.writing_picker import writing_to_pdf
from .infra.cli import ask_positive_int, ask_story_count, ask_yes_no, normalize_digits
# COMPAT-2.0(legacy-images-migration): 旧版 images 识别，2.0 移除
from .infra.compat import legacy_images_dir
from .infra.config import (ConfigError, Settings, check_workspace_config,
                           create_template, guide_text)
from .infra.io import copy_sources, find_sources
from .infra.log import (attach_file_handler, configure_logging, elapsed, task_context,
                        ui_log)
from .infra.paths import (json_dir, md_dir, output_dir, pdf_dir,
                          prepare_workspace, source_dir, validate_workspace,
                          workspace_dir)
from .infra.pdf import md_dir_to_pdf, md_dir_to_single_pdf
from .llm.client import configure as configure_client
from .llm.prompts import configure_prompts, configure_story_names

MENU: str = """请选择要执行的流程：
【词条库】
  1. 从 data/source 建立词条库（图片 OCR + txt/md 文本整理，每份素材写入 data/json 下同名 json）
  2. 给词条打分（全部素材 json 中未打分的词条，跨文件混合分组）
  3. 清除全部素材 json 中的分数（重新打分前使用）
  4. 整理写作表达（按页打标签并落盘，按标签生成两列对照 md 并转 PDF）
  5. 清除全部素材 json 中的标签（重新打标签前使用）
【写故事】
  6. 按分数概率写故事并转 PDF（前 x 个中抽 y 个，可并发生成 n 个；x=y 即取分数最高的 y 个）
  7. 走完整流程（识别 → 打分并整理写作表达 → 并发按分数概率抽词写故事 → 合并全部 md 并转 PDF）
【默写与 PDF】
  8. 为全部故事生成英文默写版 md（加横线）并转 PDF
  9. 为全部故事生成中文默写版（译文+横线）并转 PDF
  10. 把 output/md 下所有 md 转成 PDF（已有 PDF 的跳过）
  11. 合并 output/md 下所有 md 为一个文件并转 PDF
【配置】
  12. 生成配置文件模板（工作目录下 geh_settings.json）
【Headless】
  13. 读取任务 JSON 显示解析结果，输入 y 确认后执行

  0. 退出"""

# 菜单可选编号，必须与 MENU 保持一致；输入会先归一化，全角的 ９ 也算 9
CHOICES: set[str] = {"1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13"}

_LOGGER = logging.getLogger(__name__)


def read_choice() -> str:
    """读取菜单选项编号：归一化全角数字并去掉首尾空白，避免全角 ９ 被当成无效选项。

        Returns:
            归一化后的菜单选项编号字符串。
    """
    return normalize_digits(input("请输入选项编号："))


def _ask_story_params() -> tuple[int, int, int]:
    """交互读取抽词写故事的全部参数：候选词数 x、抽取词数 y、故事篇数 n。

        Returns:
            由用户输入得到的 (候选词数 x, 抽取词数 y, 故事篇数 n) 三元组。
    """
    pool_num = ask_positive_int(
        "请输入候选词条数量 x（从分数最高的前 x 个里抽，x=y 即取分数最高的 y 个）：")
    word_num = ask_positive_int("请输入要抽取的单词数量 y：")
    count = ask_story_count(STORY_CONCURRENCY)
    return pool_num, word_num, count


async def _merge_md_to_pdf() -> None:
    """把 output/md 下全部 md 合并成一份并转 PDF；合并与转换是同步阻塞调用，放进线程。

        Returns:
            无返回值；没有可合并的 md 文件时记录提示。
    """
    with task_context("合并转 PDF"):
        result = await asyncio.to_thread(md_dir_to_single_pdf)
    if result is None:
        ui_log("%s 下没有可合并的 md 文件", md_dir())


async def run_full_pipeline() -> None:
    """完整流程：识别全部素材 → 打分并整理写作表达 → 并发按分数概率抽词写故事 → 合并全部 md 转 PDF。

        参数（x、y、n 与是否逐篇转 PDF）在开始时一次性问完，执行中途不再打断用户；
        识别没有产出时提前结束，避免拿空词条库去写故事。

        Returns:
            无返回值，按上述顺序执行各流程。
    """
    pool_num, word_num, count = _ask_story_params()
    per_story_pdf = ask_yes_no(
        "是否为每篇故事单独转 PDF（最后仍会合并全部 md 再转一份 PDF）？")
    if not await import_sources():
        return
    await rank_library()
    await writing_to_pdf()
    if per_story_pdf:
        await story_to_pdf(word_num, pool_num, count=count)
    else:
        await make_stories(word_num, pool_num, count=count)
    await _merge_md_to_pdf()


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


def create_config_template() -> None:
    """选项 12：在工作目录根生成 geh_settings.json 模板；已存在时拒绝覆盖并打印原因。

        Returns:
            无返回值，模板已存在时仅记录警告并提示原因。
    """
    try:
        with elapsed("生成配置模板"):
            template_path, upper = create_template(workspace_dir())
    except ConfigError as exc:
        ui_log("%s", exc, level=logging.WARNING)
        return
    ui_log("配置文件模板已生成：%s", template_path)
    ui_log("模板已填入 base_url 与 model；api_key 为空字符串，"
           "prompts 各键为空表示使用内置提示词，填写 .md / .txt 绝对路径可替换。")
    if upper:
        ui_log("提示：上层已存在配置文件 %s；扫描从工作目录开始命中即停，"
               "之后优先生效的是新建模板：%s", upper, template_path)
    ui_log("修改配置文件后重启程序生效。")


async def run_headless_option() -> None:
    """选项 13：读取任务 JSON 并输出解析结果，输入 y 确认后顺序执行其中的任务。

        解析失败或执行失败只输出中文提示并返回菜单，不抛出异常、不退出程序。

        Returns:
            无返回值；取消或失败时仅打印提示。
    """
    raw_path = input("请输入任务 JSON 的绝对路径：").strip().strip('"')
    try:
        data = read_task_json(raw_path)
        plan = build_plan(data)
        task_path = validate_task_file(raw_path, plan)
    except TaskError as exc:
        ui_log("任务 JSON 无效：%s", exc, level=logging.WARNING)
        return
    ui_log("任务 JSON 解析结果：")
    for line in format_plan(plan, task_path):
        ui_log("%s", line)
    answer = input("输入 y 执行以上任务，其他内容返回菜单：").strip().lower()
    if answer != "y":
        ui_log("已取消，返回菜单")
        return
    ui_log("开始执行任务…")
    result = await execute_plan(plan)
    for line in format_summary(result):
        ui_log("%s", line)
    if result.ok:
        ui_log("任务完成，当前工作目录：%s", workspace_dir())
    else:
        ui_log("任务失败：%s", result.error, level=logging.ERROR)
        ui_log("已返回菜单，当前工作目录：%s", workspace_dir())


async def _recognize_sources_interactive() -> None:
    """选项 1：素材目录为空时先询问统一素材来源目录并复制，再执行统一识别流程。

        Returns:
            无返回值；用户跳过或复制失败时只记录提示不导入。
    """
    src = source_dir()
    try:
        files = find_sources(src)
    except NotADirectoryError:
        files = []
    if not files:
        source = _ask_source_dir()
        if source is None:
            ui_log("data/source 为空，未导入任何素材")
            return
        try:
            with elapsed("复制素材"):
                copy_sources(source, src)
        except (OSError, NotADirectoryError) as exc:
            ui_log("复制素材失败：%s", exc, level=logging.WARNING)
            return
    await import_sources()


async def run_choice(choice: str) -> None:
    """执行用户选择的单个流程。

        Args:
            choice: 菜单选项编号字符串，须在 CHOICES 中。

        Returns:
            无返回值，按 choice 分发到对应流程。
    """
    if choice == "1":
        await _recognize_sources_interactive()
    elif choice == "2":
        await rank_library()
    elif choice == "3":
        clear_scores(json_dir())
    elif choice == "4":
        await writing_to_pdf()
    elif choice == "5":
        clear_tags(json_dir())
    elif choice == "6":
        pool_num, word_num, count = _ask_story_params()
        await story_to_pdf(word_num, pool_num, count=count)
    elif choice == "7":
        await run_full_pipeline()
    elif choice == "8":
        await dictation_all()
    elif choice == "9":
        await dictation_zh_all()
    elif choice == "10":
        # 批量转换是同步阻塞调用，放进线程避免卡住事件循环
        with task_context("批量转 PDF"):
            converted, skipped = await asyncio.to_thread(md_dir_to_pdf)
        for pdfpath in skipped:
            ui_log("PDF 已存在，跳过：%s", pdfpath)
        if not converted and not skipped:
            ui_log("%s 下没有 md 文件", md_dir())
    elif choice == "11":
        await _merge_md_to_pdf()
    elif choice == "12":
        create_config_template()
    elif choice == "13":
        await run_headless_option()


def _menu_title(choice: str) -> str:
    """从 MENU 文案里取出选项编号对应的简短名称，供日志记录流程节点。

        Args:
            choice: 菜单选项编号字符串。

        Returns:
            该选项在 MENU 中的简短名称；未匹配时返回“选项”加编号。
    """
    prefix = f"  {choice}. "
    for line in MENU.splitlines():
        if line.startswith(prefix):
            return line[len(prefix):].split("（", 1)[0].strip()
    return f"选项{choice}"


def _ask_source_dir() -> str | None:
    """交互读取统一素材来源目录，允许直接回车跳过。

        要求目录存在且下一层至少有一个受支持的图片或 txt/md 文件；
        输入不合法时持续重问；输入空串表示跳过并返回 None。

        Returns:
            有效素材来源目录的绝对路径；用户直接回车跳过时返回 None。
    """
    while True:
        source = input(
            "请输入素材来源目录（其中的图片与 txt/md 会复制进 data/source；直接回车跳过）："
        ).strip().strip('"')
        if not source:
            ui_log("已跳过素材复制")
            return None
        if not os.path.isdir(source):
            ui_log("目录不存在：%s", source, level=logging.WARNING)
            continue
        try:
            has_sources = bool(find_sources(source))
        except NotADirectoryError:
            has_sources = False
        if not has_sources:
            ui_log("该目录下没有图片或 txt/md：%s", source, level=logging.WARNING)
            continue
        return os.path.abspath(source)


def ask_workspace() -> str:
    """交互读取工作目录：目录必须存在；没有素材时询问统一素材来源目录并复制进去。

        data/source、data、output 都不要求预先存在，prepare_workspace 会一并创建。
        没有素材（data/source 与旧版 images 都不存在）时询问来源目录：可复制图片与
        txt/md，也可直接回车跳过；复制成功后再切换工作目录，复制失败只提示并重问，
        不会留下半截素材或空的 data/source 目录。

        Returns:
            准备完成的工作目录绝对路径。
    """
    while True:
        # 去掉首尾空白，兼容从资源管理器复制的带引号路径
        path = input("请输入工作目录：").strip().strip('"')
        if not path:
            ui_log("工作目录不能为空，请重新输入")
            continue
        try:
            root = validate_workspace(path)
        except NotADirectoryError as exc:
            ui_log("%s", exc, level=logging.WARNING)
            continue
        # COMPAT-2.0(legacy-images-migration): 旧版 images 视为已有素材，2.0 移除
        has_legacy_images = os.path.isdir(legacy_images_dir(root))
        if not os.path.isdir(source_dir(root)) and not has_legacy_images:
            while True:
                source = _ask_source_dir()
                if source is None:
                    break
                try:
                    # 先复制到 root/data/source，成功后再 prepare_workspace 切换全局工作目录
                    with elapsed("复制素材"):
                        copy_sources(source, source_dir(root))
                except (OSError, NotADirectoryError) as exc:
                    ui_log("复制素材失败：%s，请重新选择素材来源目录", exc,
                           level=logging.WARNING)
                    continue
                break
        try:
            with elapsed("准备工作目录"):
                workspace = prepare_workspace(root)
        except OSError as exc:
            ui_log("无法准备工作目录：%s", exc, level=logging.ERROR, exc_info=True)
            continue
        ui_log("工作目录：%s", workspace)
        ui_log("素材目录：%s", source_dir())
        ui_log("词条库目录：%s", json_dir())
        ui_log("输出目录：%s（md：%s，pdf：%s）", output_dir(), md_dir(), pdf_dir())
        return workspace


async def interact() -> None:
    """命令行交互：先确认工作目录，然后每执行完一个流程就回到菜单，直到用户选择退出。

        整个程序生命周期共用一个事件循环（由 __main__ 里唯一的 asyncio.run 创建），
        保证 AsyncOpenAI 客户端的连接池跨流程复用，不会反复重建。

        Returns:
            无返回值；用户选择 0 退出，或配置校验失败时抛 SystemExit(1)。
    """
    # 工作目录决定 data/output 的位置，必须在执行任何流程前设定
    workspace = ask_workspace()
    attach_file_handler(workspace)
    ui_log("正在校验 API Key…")
    with elapsed("配置校验"):
        result = check_workspace_config(workspace)
    if not result.ok:
        ui_log("配置校验未通过：%s", result.error, level=logging.ERROR)
        ui_log("%s", guide_text(result))
        raise SystemExit(1)
    if result.settings is None:
        ui_log("配置校验未通过：没有得到生效配置", level=logging.ERROR)
        raise SystemExit(1)
    _apply_settings(result.settings)
    config_desc = result.settings.path or "未找到 geh_settings.json，使用内置配置与环境变量"
    ui_log("当前配置：%s", config_desc)
    _LOGGER.info("命令行入口就绪：工作目录=%s 配置=%s", workspace, config_desc)
    while True:
        ui_log("%s", MENU)
        choice = read_choice()
        if choice == "0":
            ui_log("已退出")
            return
        if choice not in CHOICES:
            ui_log("无效的选项，请重新输入")
            continue
        title = _menu_title(choice)
        with task_context(f"选项{choice}"):
            _LOGGER.info("开始执行菜单选项：%s（%s）", choice, title)
            with elapsed(f"菜单选项 {choice}（{title}）"):
                try:
                    await run_choice(choice)
                except Exception as exc:  # 单个流程失败不退出，回到菜单重新选择
                    ui_log("执行出错：%s", exc, level=logging.ERROR, exc_info=True)


if __name__ == "__main__":
    configure_logging()
    asyncio.run(interact())
