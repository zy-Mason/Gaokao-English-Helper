# Copyright (C) 2026 Mason 朱懿
"""跨模块日志链路：PDF/识别/打分/翻译任务上下文随业务日志写入工作目录日志文件。"""
import asyncio
import json
import logging
from pathlib import Path

import pytest

from src.core.schema import new_item
from src.flows import dictation, ocr, rank, story
from src.infra import log as log_mod
from src.infra import paths

pytestmark = pytest.mark.integration


def _start_log(workspace: str, monkeypatch, level: str = "INFO") -> None:
    monkeypatch.setenv(log_mod.LOG_LEVEL_ENV, level)
    log_mod.configure_logging()
    log_mod.attach_file_handler(workspace)


def _read_log(workspace: str) -> str:
    return Path(workspace, "data", "logs", "geh.log").read_text(encoding="utf-8")


def test_story_to_pdf_logs_pdf_task_context_and_failure(workspace, monkeypatch):
    _start_log(workspace, monkeypatch)
    md1 = Path(paths.md_dir()) / "s1.md"
    md2 = Path(paths.md_dir()) / "s2.md"
    md1.write_text("a", encoding="utf-8")
    md2.write_text("b", encoding="utf-8")
    fail_on = {"path": ""}

    async def fake_make_stories(word_num: int, pool_num: int | None = None,
                                count: int = 1) -> list[str]:
        return [str(md1), str(md2)]

    def fake_pdf(path: str) -> str:
        logging.getLogger("src.infra.pdf").info("转换测试 PDF：%s", Path(path).name)
        if path == fail_on["path"]:
            raise RuntimeError("pdf boom")
        return str(Path(paths.pdf_dir()) / (Path(path).stem + ".pdf"))

    monkeypatch.setattr(story, "make_stories", fake_make_stories)
    monkeypatch.setattr(story, "md_to_pdf", fake_pdf)
    asyncio.run(story.story_to_pdf(2))
    fail_on["path"] = str(md2)
    with pytest.raises(RuntimeError, match="pdf boom"):
        asyncio.run(story.story_to_pdf(2))
    log_mod.detach_file_handler()

    lines = _read_log(workspace).splitlines()
    assert any("[PDF 1/2]" in line and "s1.md" in line for line in lines)
    assert any("[PDF 2/2]" in line and "s2.md" in line for line in lines)
    assert any("[PDF 2/2]" in line and "pdf boom" in line for line in lines)


def test_ocr_and_rank_log_task_context(workspace, monkeypatch):
    _start_log(workspace, monkeypatch)
    image = Path(paths.images_dir()) / "a.jpg"
    image.write_bytes(b"x")

    async def fake_process(picpath: str) -> list[dict[str, object]]:
        logging.getLogger("src.flows.ocr").info("fake-ocr-log")
        return [new_item("hello", "你好")]

    monkeypatch.setattr(ocr, "process_images", fake_process)
    asyncio.run(ocr.recognize_dir(paths.images_dir(), paths.json_dir()))

    monkeypatch.setattr(rank, "ROUNDS", 1)
    monkeypatch.setattr(rank, "BATCH_SIZE", 10)

    async def fake_retry(messages: object, expected: int, what: str, fields: str,
                         max_attempts: int, parse: object = None,
                         expected_en: object = None) -> list[int]:
        logging.getLogger("src.flows.rank").info("fake-rank-log")
        return [5 for _ in range(expected)]

    monkeypatch.setattr(rank, "ask_json_with_retry", fake_retry)
    asyncio.run(rank.score_items([new_item("a", "甲"), new_item("b", "乙")]))
    log_mod.detach_file_handler()

    lines = _read_log(workspace).splitlines()
    assert any("[识别 1/1]" in line and "fake-ocr-log" in line for line in lines)
    assert any("[打分 第1轮 1/1组]" in line and "fake-rank-log" in line
               for line in lines)


def test_dictation_zh_pdf_logs_pdf_task_context(workspace, monkeypatch):
    _start_log(workspace, monkeypatch)
    source = Path(paths.md_dir()) / "story.md"
    source.write_text("critics said **hello world**", encoding="utf-8")
    Path(paths.story_json_path(str(source))).write_text(
        json.dumps({"story": "critics said **hello world**", "items": []}),
        encoding="utf-8")

    async def fake_retry(messages: list[dict[str, str]], expected: int, what: str,
                         fields: str, max_attempts: int, parse: object = None,
                         expected_en: object = None) -> dict[tuple[str, str], str]:
        payload = json.loads(messages[1]["content"])
        return {(item["en"], item["context"]): "你好世界" for item in payload}

    def fake_pdf(path: str) -> str:
        logging.getLogger("src.infra.pdf").info("默写测试 PDF：%s", Path(path).name)
        return str(Path(paths.pdf_dir()) / "story_dictation_zh.pdf")

    monkeypatch.setattr(dictation, "ask_json_with_retry", fake_retry)
    monkeypatch.setattr(dictation, "md_to_pdf", fake_pdf)
    asyncio.run(dictation.dictation_zh(str(source)))
    log_mod.detach_file_handler()

    lines = _read_log(workspace).splitlines()
    assert any("[PDF 1/1]" in line and "story_dictation_zh.md" in line
               for line in lines)
