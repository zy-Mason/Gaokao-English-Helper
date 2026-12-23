# Copyright (C) 2026 Mason 朱懿
"""词条库读写：单文件 save/load 往返、目录汇总、坏文件跳过与清除分数/标签。"""
import logging
from pathlib import Path

import pytest

from src.core import schema, store
from src.infra import paths

pytestmark = pytest.mark.unit


def test_save_load_roundtrip(workspace):
    path = paths.item_json_path("images/a.jpg")
    store.save_items([schema.new_item("apple", "苹果")], path)
    assert [item[schema.EN_KEY] for item in store.load_items(path)] == ["apple"]


def test_load_library_groups_by_file_and_flattens(workspace):
    first = paths.item_json_path("images/a.jpg")
    second = paths.item_json_path("images/b.png")
    store.save_items([schema.new_item("apple", "苹果")], first)
    store.save_items([schema.new_item("banana", "香蕉"), schema.new_item("cat", "猫")], second)
    groups = store.load_library(paths.json_dir())
    assert [path for path, _ in groups] == [first, second]
    assert [item[schema.EN_KEY] for item in store.flatten_library(groups)] == [
        "apple", "banana", "cat"]


def test_load_library_skips_broken_file_and_keeps_others(workspace, caplog):
    good = paths.item_json_path("images/a.jpg")
    store.save_items([schema.new_item("apple", "苹果")], good)
    broken = paths.item_json_path("images/broken.jpg")
    Path(broken).write_text("{not json", encoding="utf-8")
    groups = store.load_library(paths.json_dir())
    assert [path for path, _ in groups] == [good]
    assert any(record.levelno == logging.WARNING for record in caplog.records)


def test_load_library_missing_dir_returns_empty(tmp_path):
    assert store.load_library(str(tmp_path / "missing")) == []


def test_clear_scores_counts_scored_and_resets_all(workspace):
    first = paths.item_json_path("images/a.jpg")
    second = paths.item_json_path("images/b.jpg")
    store.save_items([{**schema.new_item("b", "波"), schema.SCORE_KEY: 7.0},
                      schema.new_item("c", "次")], first)
    store.save_items([{**schema.new_item("d", "地"), schema.SCORE_KEY: 5.5}], second)
    assert store.clear_scores(paths.json_dir()) == 2
    assert [item[schema.SCORE_KEY] for item in store.load_items(first)] == [None, None]
    assert [item[schema.SCORE_KEY] for item in store.load_items(second)] == [None]


def test_load_items_empty_file_returns_empty_list(tmp_path):
    path = tmp_path / "a.json"
    path.write_text("", encoding="utf-8")
    assert store.load_items(str(path)) == []


@pytest.mark.parametrize("payload", ['{"other": []}', "[]"])
def test_load_items_rejects_missing_items_key(tmp_path, payload):
    path = tmp_path / "a.json"
    path.write_text(payload, encoding="utf-8")
    with pytest.raises(ValueError):
        store.load_items(str(path))


@pytest.mark.parametrize("payload", ['{"items": {}}', '{"items": ["apple"]}'])
def test_load_items_rejects_non_object_item_list(tmp_path, payload):
    path = tmp_path / "a.json"
    path.write_text(payload, encoding="utf-8")
    with pytest.raises(ValueError):
        store.load_items(str(path))


def test_clear_scores_empty_library_returns_zero(tmp_path, caplog):
    directory = tmp_path / "json"
    directory.mkdir()
    assert store.clear_scores(str(directory)) == 0
    assert any(record.levelno == logging.INFO for record in caplog.records)


def test_clear_tags_counts_tagged_and_resets_all(workspace):
    first = paths.item_json_path("images/a.jpg")
    second = paths.item_json_path("images/b.jpg")
    store.save_items([{**schema.new_item("b", "波"), schema.TAG_KEY: "practical"},
                      {**schema.new_item("c", "次"), schema.TAG_KEY: "bad"}], first)
    store.save_items([{**schema.new_item("d", "地"), schema.TAG_KEY: "both"}], second)
    assert store.clear_tags(paths.json_dir()) == 2
    assert [item[schema.TAG_KEY] for item in store.load_items(first)] == [None, None]
    assert [item[schema.TAG_KEY] for item in store.load_items(second)] == [None]


def test_clear_tags_empty_library_returns_zero(tmp_path, caplog):
    directory = tmp_path / "json"
    directory.mkdir()
    assert store.clear_tags(str(directory)) == 0
    assert any(record.levelno == logging.INFO for record in caplog.records)
