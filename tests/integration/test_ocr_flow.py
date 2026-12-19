# Copyright (C) 2026 Mason 朱懿
"""OCR 编排与落盘：空目录不发请求；每张图片写同名 json；已存在则跳过不调模型。"""
import asyncio
import os
from pathlib import Path

import pytest

from src.core import schema, store
from src.flows import ocr
from src.infra import paths

pytestmark = pytest.mark.integration


def _fake_process(calls: list[str]):
    """把 process_images 换成不调模型的假实现，记录被识别的图片名。"""
    async def fake(picpath: str) -> list[schema.WordItem]:
        calls.append(os.path.basename(picpath))
        return [schema.new_item("apple", "苹果")]
    return fake


def test_recognize_images_empty_dir_returns_none(workspace):
    assert asyncio.run(ocr.recognize_images()) is None


def test_recognize_images_writes_one_json_per_image(workspace, monkeypatch):
    images = Path(paths.images_dir())
    (images / "unit1.jpg").write_bytes(b"")
    (images / "unit2.png").write_bytes(b"")
    calls: list[str] = []
    monkeypatch.setattr(ocr, "process_images", _fake_process(calls))

    assert asyncio.run(ocr.recognize_images()) == paths.json_dir()

    assert sorted(calls) == ["unit1.jpg", "unit2.png"]
    names = sorted(path.name for path in Path(paths.json_dir()).glob("*.json"))
    assert names == ["unit1.json", "unit2.json"]
    items = store.load_items(paths.item_json_path(str(images / "unit1.jpg")))
    assert [item[schema.EN_KEY] for item in items] == ["apple"]
    assert all(item[schema.SCORE_KEY] is None for item in items)


def test_recognize_images_skips_existing_json_without_calling_model(workspace, monkeypatch):
    images = Path(paths.images_dir())
    (images / "unit1.jpg").write_bytes(b"")
    existing = paths.item_json_path(str(images / "unit1.jpg"))
    store.save_items([schema.new_item("apple", "苹果")], existing)
    calls: list[str] = []
    monkeypatch.setattr(ocr, "process_images", _fake_process(calls))

    # 全部跳过时仍返回词条库目录，已有词条可以继续打分与写故事
    assert asyncio.run(ocr.recognize_images()) == paths.json_dir()
    assert calls == []
    assert [item[schema.EN_KEY] for item in store.load_items(existing)] == ["apple"]


def test_recognize_images_dedupes_images_sharing_stem(workspace, monkeypatch):
    images = Path(paths.images_dir())
    (images / "a.jpg").write_bytes(b"")
    (images / "a.png").write_bytes(b"")
    monkeypatch.setattr(ocr, "process_images", _fake_process([]))

    asyncio.run(ocr.recognize_images())

    names = sorted(path.name for path in Path(paths.json_dir()).glob("*.json"))
    assert names == ["a.json", "a_2.json"]


def test_recognize_images_continues_when_one_image_fails(workspace, monkeypatch):
    images = Path(paths.images_dir())
    (images / "bad.jpg").write_bytes(b"")
    (images / "good.jpg").write_bytes(b"")

    async def fake(picpath: str) -> list[schema.WordItem]:
        if os.path.basename(picpath) == "bad.jpg":
            raise RuntimeError("模型调用失败")
        return [schema.new_item("apple", "苹果")]

    monkeypatch.setattr(ocr, "process_images", fake)
    assert asyncio.run(ocr.recognize_images()) == paths.json_dir()
    names = sorted(path.name for path in Path(paths.json_dir()).glob("*.json"))
    assert names == ["good.json"]
