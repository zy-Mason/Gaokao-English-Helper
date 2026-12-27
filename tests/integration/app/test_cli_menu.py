# Copyright (C) 2026 Mason 朱懿
"""CLI 菜单与入口配置应用：合并后的抽词写故事、完整流程参数交互与执行顺序。"""
import asyncio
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
    async def recognize_images() -> bool:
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

    monkeypatch.setattr(main_cli, "recognize_images", recognize_images)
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


@pytest.mark.parametrize("entry", ["main_cli", "main_web"])
def test_apply_settings_passes_story_names_to_prompts(monkeypatch, entry) -> None:
    """CLI 与 Web 入口都把 settings.story_names 应用到故事人名候选池。"""
    from src import main_web
    from src.infra.config import Settings
    from src.llm import prompts

    module = main_cli if entry == "main_cli" else main_web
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
