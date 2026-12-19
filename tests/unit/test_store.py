# Copyright (C) 2026 Mason 朱懿
"""词条库读写：save/load 往返与清除分数。"""
import pytest

from src.core import schema, store
from src.infra import paths

pytestmark = pytest.mark.unit


def test_save_load_roundtrip(workspace):
    words = paths.words_json_path()
    store.save_items([schema.new_item("apple", "苹果")], words)
    assert [item[schema.EN_KEY] for item in store.load_items(words)] == ["apple"]


def test_clear_scores_counts_scored_and_resets_all(workspace):
    words = paths.words_json_path()
    store.save_items([{**schema.new_item("b", "波"), schema.SCORE_KEY: 7.0},
                      schema.new_item("c", "次")], words)
    assert store.clear_scores(words) == 1
    assert [item[schema.SCORE_KEY] for item in store.load_items(words)] == [None, None]


def test_load_items_empty_file_returns_empty_list(tmp_path):
    path = tmp_path / "words.json"
    path.write_text("", encoding="utf-8")
    assert store.load_items(str(path)) == []


@pytest.mark.parametrize("payload", ['{"other": []}', "[]"])
def test_load_items_rejects_missing_items_key(tmp_path, payload):
    path = tmp_path / "words.json"
    path.write_text(payload, encoding="utf-8")
    with pytest.raises(ValueError, match="缺少 items 列表"):
        store.load_items(str(path))


@pytest.mark.parametrize("payload", ['{"items": {}}', '{"items": ["apple"]}'])
def test_load_items_rejects_non_object_item_list(tmp_path, payload):
    path = tmp_path / "words.json"
    path.write_text(payload, encoding="utf-8")
    with pytest.raises(ValueError, match="格式不合法"):
        store.load_items(str(path))


def test_clear_scores_empty_library_returns_zero(tmp_path):
    path = tmp_path / "words.json"
    path.write_text("", encoding="utf-8")
    assert store.clear_scores(str(path)) == 0
    assert path.read_text(encoding="utf-8") == ""
