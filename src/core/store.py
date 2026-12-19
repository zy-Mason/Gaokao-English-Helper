# Copyright (C) 2026 Mason 朱懿
"""词条库读写：唯一词条库文件的读取、写回与分数清除。

路径由调用方给出，本模块不持有默认路径，也不依赖工作目录状态。
"""
import json
from typing import cast

from ..infra.io import get_file_object

from .schema import ITEMS_KEY, SCORE_KEY, WordItem, has_score

__all__ = ["clear_scores", "load_items", "save_items"]


def load_items(path: str) -> list[WordItem]:
    """读取指定词条库文件并返回词条列表；文件为空时视为还没有任何词条。

    内容不是 {"items": [ {...}, ... ]} 结构时抛 ValueError：畸形文件不能让调用方
    拿到非列表结果（否则下游遍历时会以 AttributeError 之类的异常炸掉，Web 首页直接 500）。
    """
    with get_file_object(path, "r") as datafile:
        text = datafile.read()
    if not text.strip():
        return []
    try:
        items = json.loads(text)[ITEMS_KEY]
    except (KeyError, TypeError) as exc:
        raise ValueError(f"词条库缺少 {ITEMS_KEY} 列表：{path}") from exc
    if not isinstance(items, list) or not all(isinstance(item, dict) for item in items):
        raise ValueError(f"词条库格式不合法，{ITEMS_KEY} 应是词条对象列表：{path}")
    return cast(list[WordItem], items)


def save_items(items: list[WordItem], path: str) -> str:
    """把词条列表整体写回指定词条库文件，返回文件路径。"""
    with get_file_object(path, "w") as datafile:
        json.dump({ITEMS_KEY: items}, datafile, ensure_ascii=False, indent=4)
    return path


def clear_scores(path: str) -> int:
    """把词条库中所有词条的分数置为 None，供重新打分；返回被清除的分数个数。"""
    items = load_items(path)
    if not items:
        print(f"{path} 为空，没有需要清除的分数")
        return 0
    cleared = 0
    for item in items:
        if has_score(item):
            cleared += 1
        item[SCORE_KEY] = None
    save_items(items, path)
    print(f"已清除 {cleared} 个词条的分数，写回：{path}")
    return cleared
