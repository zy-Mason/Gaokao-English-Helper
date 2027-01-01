# Copyright (C) 2026 Mason 朱懿
"""CLI 菜单与入口配置应用：合并后的抽词写故事、完整流程参数交互与执行顺序。"""
import asyncio
import json
import logging
import re

import pytest

from src import main_cli

pytestmark = pytest.mark.integration


def _feed_inputs(monkeypatch, answers: list[str], events: list[object]) -> None:
    """让 input 依次返回给定回答，并在共享事件流里记录每次交互。"""
    answers_iter = iter(answers)

    def fake_input(prompt: str = "") -> str:
        events.append("input")
        return next(answers_iter)

    monkeypatch.setattr("builtins.input", fake_input)


def _stub_flows(monkeypatch, events: list[object]) -> None:
    """用记录事件的假流程替换外部调用，避免真实 IO 与模型请求。"""
    async def import_sources() -> bool:
        events.append("recognize")
        return True

    async def rank_library() -> None:
        events.append("rank")

    async def writing_to_pdf() -> None:
        events.append("writing_to_pdf")

    async def story_to_pdf(word_num: int, pool_num: int | None = None,
                           count: int = 1) -> None:
        events.append(("story_to_pdf", word_num, pool_num, count))

    async def make_stories(word_num: int, pool_num: int | None = None,
                           count: int = 1) -> list[str]:
        events.append(("make_stories", word_num, pool_num, count))
        return []

    def md_dir_to_single_pdf() -> tuple[str, str] | None:
        events.append("md_dir_to_single_pdf")
        return ("merged.md", "merged.pdf")

    monkeypatch.setattr(main_cli, "import_sources", import_sources)
    monkeypatch.setattr(main_cli, "rank_library", rank_library)
    monkeypatch.setattr(main_cli, "writing_to_pdf", writing_to_pdf)
    monkeypatch.setattr(main_cli, "story_to_pdf", story_to_pdf)
    monkeypatch.setattr(main_cli, "make_stories", make_stories)
    monkeypatch.setattr(main_cli, "md_dir_to_single_pdf", md_dir_to_single_pdf)


def test_choices_match_menu_numbering() -> None:
    """菜单里出现的编号与 CHOICES 完全一致，顺延重排不会漏改。"""
    numbered = set()
    for line in main_cli.MENU.splitlines():
        match = re.match(r"^\s*(\d+)\.\s", line)
        if match:
            numbered.add(match.group(1))
    assert main_cli.CHOICES == numbered - {"0"}


def test_choice_6_asks_x_y_n_and_passes_pool(monkeypatch) -> None:
    """合并后的选项 6 询问 x、y、n，把 x 作为 pool_num 传给 story_to_pdf。"""
    events: list[object] = []
    _stub_flows(monkeypatch, events)
    _feed_inputs(monkeypatch, ["60", "20", "2"], events)

    asyncio.run(main_cli.run_choice("6"))

    assert events == ["input", "input", "input", ("story_to_pdf", 20, 60, 2)]


def test_choice_6_x_equals_y_uses_top_items(monkeypatch) -> None:
    """x=y 时等价于取分数最高的 y 个词。"""
    events: list[object] = []
    _stub_flows(monkeypatch, events)
    _feed_inputs(monkeypatch, ["20", "20", "1"], events)

    asyncio.run(main_cli.run_choice("6"))

    assert events == ["input", "input", "input", ("story_to_pdf", 20, 20, 1)]


def test_choice_8_generates_english_dictation_for_all_stories(monkeypatch) -> None:
    """选项 8 不再询问路径，直接为全部故事生成英文默写版。"""
    events: list[object] = []

    async def dictation_all() -> list[tuple[str, str]]:
        events.append("dictation_all")
        return []

    monkeypatch.setattr(main_cli, "dictation_all", dictation_all)

    asyncio.run(main_cli.run_choice("8"))

    assert events == ["dictation_all"]


def test_choice_9_generates_chinese_dictation_for_all_stories(monkeypatch) -> None:
    """选项 9 直接为全部故事生成中文默写版。"""
    events: list[object] = []

    async def dictation_zh_all() -> list[tuple[str, str]]:
        events.append("dictation_zh_all")
        return []

    monkeypatch.setattr(main_cli, "dictation_zh_all", dictation_zh_all)

    asyncio.run(main_cli.run_choice("9"))

    assert events == ["dictation_zh_all"]


def test_apply_settings_passes_story_names_to_prompts(monkeypatch) -> None:
    """CLI 入口把 settings.story_names 应用到故事人名候选池。"""
    from src.infra.config import Settings
    from src.llm import prompts

    module = main_cli
    monkeypatch.setattr(module, "configure_client", lambda *args: None)
    monkeypatch.setattr(module, "configure_prompts", lambda *args: None)
    settings = Settings(None, "sk-test", "https://example.com/", "model",
                        story_names=("Alice", "Bob"))

    module._apply_settings(settings)

    assert prompts.get_story_names() == ("Alice", "Bob")


def test_full_pipeline_collects_all_params_before_running(monkeypatch) -> None:
    """完整流程先把全部参数问完再执行，默认不逐篇转 PDF，最后合并全部 md 转 PDF。"""
    events: list[object] = []
    _stub_flows(monkeypatch, events)
    _feed_inputs(monkeypatch, ["60", "20", "3", ""], events)

    asyncio.run(main_cli.run_full_pipeline())

    assert events == [
        "input", "input", "input", "input",
        "recognize", "rank", "writing_to_pdf",
        ("make_stories", 20, 60, 3),
        "md_dir_to_single_pdf",
    ]


def test_full_pipeline_can_keep_per_story_pdf(monkeypatch) -> None:
    """用户选择逐篇转 PDF 时改用 story_to_pdf，仍会在末尾合并全部 md。"""
    events: list[object] = []
    _stub_flows(monkeypatch, events)
    _feed_inputs(monkeypatch, ["60", "20", "2", "y"], events)

    asyncio.run(main_cli.run_full_pipeline())

    assert events == [
        "input", "input", "input", "input",
        "recognize", "rank", "writing_to_pdf",
        ("story_to_pdf", 20, 60, 2),
        "md_dir_to_single_pdf",
    ]


def _write_task_file(tmp_path) -> tuple[str, str]:
    """在临时工作目录内写入任务 JSON；返回 (工作目录, 任务 JSON 路径)。"""
    ws = tmp_path / "ws"
    (ws / "data" / "source").mkdir(parents=True)
    (ws / "data" / "source" / "unit1.jpg").write_bytes(b"img")
    task_file = ws / "task.json"
    task_file.write_text(json.dumps({
        "workspace": str(ws),
        "tasks": [
            {"action": "ocr"},
            {"action": "story", "pool_num": 60, "word_num": 10, "count": 2},
        ],
    }), encoding="utf-8")
    return str(ws), str(task_file)


def test_choice_1_prompts_material_source_when_empty(workspace, tmp_path, monkeypatch):
    """选项 1 发现 data/source 为空时询问统一素材来源目录，复制后执行统一识别。"""
    from pathlib import Path

    from src.infra import paths

    events: list[object] = []
    source = tmp_path / "materials"
    source.mkdir()
    (source / "note.txt").write_text("apple 苹果", encoding="utf-8")

    async def fake_import() -> str:
        events.append("import")
        return paths.json_dir()

    monkeypatch.setattr(main_cli, "import_sources", fake_import)
    _feed_inputs(monkeypatch, [str(source)], events)

    asyncio.run(main_cli.run_choice("1"))

    assert events == ["input", "import"]
    copied = Path(paths.source_dir()) / "note.txt"
    assert copied.read_text(encoding="utf-8") == "apple 苹果"
    assert (tmp_path / "materials" / "note.txt").exists()


def test_choice_1_does_not_prompt_when_source_exists(workspace, monkeypatch):
    """选项 1 在 data/source 已有素材时不询问来源目录，直接执行识别。"""
    from pathlib import Path

    from src.infra import paths

    (Path(paths.source_dir()) / "unit1.txt").write_text("apple 苹果", encoding="utf-8")
    events: list[object] = []

    async def fake_import() -> str:
        events.append("import")
        return paths.json_dir()

    monkeypatch.setattr(main_cli, "import_sources", fake_import)
    _feed_inputs(monkeypatch, [], events)

    asyncio.run(main_cli.run_choice("1"))

    assert events == ["import"]


def test_choice_1_skips_when_source_prompt_empty(workspace, tmp_path, monkeypatch):
    """选项 1 素材为空且用户回车跳过时不调用识别流程。"""
    events: list[object] = []

    async def fake_import() -> str:
        events.append("import")
        return ""

    monkeypatch.setattr(main_cli, "import_sources", fake_import)
    _feed_inputs(monkeypatch, [""], events)

    asyncio.run(main_cli.run_choice("1"))

    assert events == ["input"]


def test_choice_13_previews_plan_and_cancels(tmp_path, monkeypatch, caplog):
    """选项 13 输出解析结果，输入非 y 时不执行并返回菜单。"""
    from src.flows import headless

    _ws, task_file = _write_task_file(tmp_path)
    called: list[object] = []

    async def fake_execute(plan):
        called.append(plan)
        return headless.ExecutionResult(True, "", "", ())

    monkeypatch.setattr(main_cli, "execute_plan", fake_execute)
    _feed_inputs(monkeypatch, [task_file, "n"], [])
    caplog.set_level(logging.INFO, logger="src.ui")

    asyncio.run(main_cli.run_choice("13"))

    messages = [record.getMessage() for record in caplog.records]
    assert any("任务 JSON 解析结果" in message for message in messages)
    assert any("ocr —— 从 data/source 建立词条库" in message for message in messages)
    assert any("候选词条 x=60，抽取词数 y=10，故事篇数 n=2" in message
               for message in messages)
    assert any("已取消" in message for message in messages)
    assert called == []


def test_choice_13_executes_after_confirmation(tmp_path, monkeypatch, caplog):
    """选项 13 输入 y 后执行任务并输出中文摘要。"""
    from src.flows import headless

    _ws, task_file = _write_task_file(tmp_path)
    called: list[object] = []

    async def fake_execute(plan):
        called.append(plan)
        return headless.ExecutionResult(
            True, "", "",
            (headless.TaskResult("ocr", True), headless.TaskResult("story", True)))

    monkeypatch.setattr(main_cli, "execute_plan", fake_execute)
    _feed_inputs(monkeypatch, [task_file, "y"], [])
    caplog.set_level(logging.INFO, logger="src.ui")

    asyncio.run(main_cli.run_choice("13"))

    messages = [record.getMessage() for record in caplog.records]
    assert len(called) == 1
    assert [task.action for task in called[0].tasks] == ["ocr", "story"]
    assert any("任务全部完成：共 2 步" in message for message in messages)


def test_choice_13_accepts_task_json_outside_workspace(tmp_path, monkeypatch, caplog):
    """选项 13 接受位于工作目录之外的任务 JSON。"""
    from src.flows import headless

    ws = tmp_path / "ws"
    (ws / "data" / "source").mkdir(parents=True)
    (ws / "data" / "source" / "unit1.jpg").write_bytes(b"img")
    scripts = tmp_path / "scripts"
    scripts.mkdir()
    task_file = scripts / "task.json"
    task_file.write_text(json.dumps({
        "workspace": str(ws),
        "tasks": [{"action": "ocr"}],
    }), encoding="utf-8")
    called: list[object] = []

    async def fake_execute(plan):
        called.append(plan)
        return headless.ExecutionResult(True, "", "", ())

    monkeypatch.setattr(main_cli, "execute_plan", fake_execute)
    _feed_inputs(monkeypatch, [str(task_file), "n"], [])
    caplog.set_level(logging.INFO, logger="src.ui")

    asyncio.run(main_cli.run_choice("13"))

    messages = [record.getMessage() for record in caplog.records]
    assert any("任务 JSON 解析结果" in message for message in messages)
    assert not any("任务 JSON 无效" in message for message in messages)
    assert called == []


def test_choice_13_reports_invalid_json_and_returns(tmp_path, monkeypatch, caplog):
    """选项 13 遇到无效任务 JSON 时只提示并返回，不抛异常、不执行。"""
    ws = tmp_path / "ws"
    (ws / "data" / "source").mkdir(parents=True)
    broken = ws / "task.json"
    broken.write_text(json.dumps({"workspace": str(ws), "tasks": []}),
                      encoding="utf-8")
    _feed_inputs(monkeypatch, [str(broken)], [])
    caplog.set_level(logging.WARNING, logger="src.ui")

    asyncio.run(main_cli.run_choice("13"))

    messages = [record.getMessage() for record in caplog.records]
    assert any("任务 JSON 无效" in message and "tasks" in message
               for message in messages)
