# Copyright (C) 2026 Mason 朱懿
"""词条库读写：save/load 往返与清除分数。"""
from src.core import schema, store
from src.infra import paths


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
