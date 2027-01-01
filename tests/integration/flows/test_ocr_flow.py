# Copyright (C) 2026 Mason 朱懿
"""统一素材导入编排：图片与文本共用命名、跳过、失败隔离与落盘规则。"""
import asyncio
import os
from pathlib import Path

import pytest

from src.core import schema, store
from src.flows import source_import, text_import
from src.infra import paths

pytestmark = pytest.mark.integration


def _fake_image_process(calls: list[str]):
    """把 process_images 换成不调模型的假实现，记录被处理的图片名。"""
    async def fake(picpath: str) -> list[schema.WordItem]:
        calls.append(os.path.basename(picpath))
        return [schema.new_item("apple", "苹果")]
    return fake


def _fake_text_process(calls: list[str]):
    """把 process_text_file 换成不调模型的假实现，记录被处理的文本名。"""
    async def fake(text_path: str) -> list[schema.WordItem]:
        calls.append(os.path.basename(text_path))
        return [schema.new_item("banana", "香蕉")]
    return fake


def test_import_sources_empty_dir_returns_none(workspace):
    assert asyncio.run(source_import.import_sources()) is None


def test_import_sources_missing_source_dir_returns_none(workspace):
    Path(paths.source_dir()).rmdir()
    assert asyncio.run(source_import.import_sources()) is None


def test_import_sources_writes_one_json_per_image(workspace, monkeypatch):
    source = Path(paths.source_dir())
    (source / "unit1.jpg").write_bytes(b"")
    (source / "unit2.png").write_bytes(b"")
    calls: list[str] = []
    monkeypatch.setattr(source_import, "process_images", _fake_image_process(calls))

    assert asyncio.run(source_import.import_sources()) == paths.json_dir()

    assert sorted(calls) == ["unit1.jpg", "unit2.png"]
    names = sorted(path.name for path in Path(paths.json_dir()).glob("*.json"))
    assert names == ["unit1.json", "unit2.json"]
    items = store.load_items(paths.item_json_path(str(source / "unit1.jpg")))
    assert [item[schema.EN_KEY] for item in items] == ["apple"]
    assert all(item[schema.SCORE_KEY] is None for item in items)


def test_import_sources_processes_text_files_with_same_rules(workspace, monkeypatch):
    source = Path(paths.source_dir())
    (source / "unit1.txt").write_text("apple 苹果", encoding="utf-8")
    (source / "unit2.md").write_text("# 笔记\nbanana 香蕉", encoding="utf-8")
    calls: list[str] = []
    monkeypatch.setattr(source_import, "process_text_file", _fake_text_process(calls))

    assert asyncio.run(source_import.import_sources()) == paths.json_dir()

    assert sorted(calls) == ["unit1.txt", "unit2.md"]
    names = sorted(path.name for path in Path(paths.json_dir()).glob("*.json"))
    assert names == ["unit1.json", "unit2.json"]
    items = store.load_items(paths.item_json_path(str(source / "unit2.md")))
    assert [item[schema.EN_KEY] for item in items] == ["banana"]


def test_import_sources_assigns_suffix_across_image_and_text_same_stem(workspace, monkeypatch):
    source = Path(paths.source_dir())
    (source / "a.jpg").write_bytes(b"")
    (source / "a.txt").write_text("apple 苹果", encoding="utf-8")
    monkeypatch.setattr(source_import, "process_images", _fake_image_process([]))
    monkeypatch.setattr(source_import, "process_text_file", _fake_text_process([]))

    asyncio.run(source_import.import_sources())

    names = sorted(path.name for path in Path(paths.json_dir()).glob("*.json"))
    assert names == ["a.json", "a_2.json"]


def test_import_sources_skips_existing_json_without_calling_model(workspace, monkeypatch):
    source = Path(paths.source_dir())
    (source / "unit1.txt").write_text("apple 苹果", encoding="utf-8")
    existing = paths.item_json_path(str(source / "unit1.txt"))
    store.save_items([schema.new_item("apple", "苹果")], existing)
    calls: list[str] = []
    monkeypatch.setattr(source_import, "process_text_file", _fake_text_process(calls))

    # 全部跳过时仍返回词条库目录，已有词条可以继续打分与写故事
    assert asyncio.run(source_import.import_sources()) == paths.json_dir()
    assert calls == []
    assert [item[schema.EN_KEY] for item in store.load_items(existing)] == ["apple"]


def test_import_sources_continues_when_one_source_fails(workspace, monkeypatch):
    source = Path(paths.source_dir())
    (source / "bad.jpg").write_bytes(b"")
    (source / "good.txt").write_text("apple 苹果", encoding="utf-8")

    async def fail_image(picpath: str) -> list[schema.WordItem]:
        raise RuntimeError("模型调用失败")

    monkeypatch.setattr(source_import, "process_images", fail_image)
    monkeypatch.setattr(source_import, "process_text_file", _fake_text_process([]))
    assert asyncio.run(source_import.import_sources()) == paths.json_dir()
    names = sorted(path.name for path in Path(paths.json_dir()).glob("*.json"))
    assert names == ["good.json"]


def test_import_sources_text_chunk_failure_writes_no_partial_json(workspace, monkeypatch):
    source = Path(paths.source_dir())
    (source / "notes.txt").write_text("# 第一节\nfirst 第一\n\n# 第二节\nsecond 第二", encoding="utf-8")
    calls: list[str] = []

    async def fail_second(chunk: str) -> list[schema.WordItem]:
        calls.append(chunk)
        if len(calls) == 1:
            return [schema.new_item("first", "第一")]
        raise RuntimeError("模型调用失败")

    monkeypatch.setattr(text_import, "aijsoner", fail_second)
    assert asyncio.run(source_import.import_sources()) is None
    assert len(calls) == 2
    assert not list(Path(paths.json_dir()).glob("*.json"))


def test_import_sources_ignores_unsupported_files(workspace, monkeypatch):
    source = Path(paths.source_dir())
    (source / "notes.pdf").write_bytes(b"pdf")
    (source / "data.json").write_text("{}", encoding="utf-8")
    calls: list[str] = []
    monkeypatch.setattr(source_import, "process_images", _fake_image_process(calls))
    monkeypatch.setattr(source_import, "process_text_file", _fake_text_process(calls))

    assert asyncio.run(source_import.import_sources()) is None
    assert calls == []
