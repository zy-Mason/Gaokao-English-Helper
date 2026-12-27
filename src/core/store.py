# Copyright (C) 2026 Mason 朱懿
"""词条库读写：每张图片对应一个同名词条文件，支持单文件读写、目录汇总与分数/标签清除。

路径由调用方给出，本模块不持有默认路径，也不依赖工作目录状态。
"""
import json
import logging
from typing import cast

from ..infra.io import find_json_files, get_file_object
from ..infra.log import elapsed, ui_log

from .schema import (ITEMS_KEY, SCORE_KEY, TAG_KEY, WordItem, has_score,
                     has_tag)

__all__ = [
    "clear_scores", "clear_tags", "flatten_library", "load_items", "load_library",
    "save_items",
]


def load_items(path: str) -> list[WordItem]:
    """读取指定词条库文件并返回词条列表；文件为空时视为还没有任何词条。

        内容不是 {"items": [ {...}, ... ]} 结构时抛 ValueError：畸形文件不能让调用方
        拿到非列表结果（否则下游遍历时会以 AttributeError 之类的异常炸掉，Web 首页直接 500）。

        Args:
            path: 词条库 JSON 文件路径。

        Returns:
            文件中的词条列表；文件为空时返回空列表，结构不合法时抛 ValueError。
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
    """把词条列表整体写回指定词条库文件，返回文件路径。

        Args:
            items: 要写入的词条列表。
            path: 目标词条库 JSON 文件路径。

        Returns:
            写入的文件路径 path。
    """
    with get_file_object(path, "w") as datafile:
        json.dump({ITEMS_KEY: items}, datafile, ensure_ascii=False, indent=4)
    return path


def load_library(directory: str) -> list[tuple[str, list[WordItem]]]:
    """读取目录下全部词条文件，按文件名排序返回 [(文件路径, 词条列表), ...]。

        目录不存在时返回空列表（首次识别前还没有词条文件）。单个文件畸形时记录
        原因并跳过，不让一张图片的坏文件挡住其它图片的词条。

        Args:
            directory: 存放词条 JSON 文件的目录路径。

        Returns:
            按文件名排序的 (文件路径, 词条列表) 列表，无法读取的文件会被跳过。
    """
    groups: list[tuple[str, list[WordItem]]] = []
    for path in find_json_files(directory):
        try:
            groups.append((path, load_items(path)))
        except (ValueError, OSError) as exc:
            ui_log("跳过无法读取的词条文件：%s：%s", path, exc, level=logging.WARNING)
    return groups


def flatten_library(groups: list[tuple[str, list[WordItem]]]) -> list[WordItem]:
    """把按文件分组的词条汇总成一份列表，供打分与写故事在全局范围内选词。

        Args:
            groups: 按文件分组的词条列表，每组为 (文件路径, 词条列表)。

        Returns:
            合并所有分组后的单一词条列表。
    """
    return [item for _, items in groups for item in items]


def clear_scores(directory: str) -> int:
    """把目录下全部词条文件的分数置为 None，供重新打分；返回被清除的分数个数。

        Args:
            directory: 存放词条 JSON 文件的目录路径。

        Returns:
            被清除分数的词条个数；目录下没有词条文件时返回 0。
    """
    with elapsed("清除分数"):
        groups = load_library(directory)
        if not groups:
            ui_log("%s 下没有词条文件，没有需要清除的分数", directory)
            return 0
        cleared = 0
        for path, items in groups:
            if not items:
                continue
            for item in items:
                if has_score(item):
                    cleared += 1
                item[SCORE_KEY] = None
            save_items(items, path)
        ui_log("已清除 %d 个词条的分数，写回 %d 个词条文件：%s",
               cleared, len(groups), directory)
        return cleared


def clear_tags(directory: str) -> int:
    """把目录下全部词条文件的标签置为 None，供重新打标签；返回被清除的标签个数。

        Args:
            directory: 存放词条 JSON 文件的目录路径。

        Returns:
            被清除标签的词条个数；目录下没有词条文件时返回 0。
    """
    with elapsed("清除标签"):
        groups = load_library(directory)
        if not groups:
            ui_log("%s 下没有词条文件，没有需要清除的标签", directory)
            return 0
        cleared = 0
        for path, items in groups:
            if not items:
                continue
            for item in items:
                if has_tag(item):
                    cleared += 1
                item[TAG_KEY] = None
            save_items(items, path)
        ui_log("已清除 %d 个词条的标签，写回 %d 个词条文件：%s",
               cleared, len(groups), directory)
        return cleared
