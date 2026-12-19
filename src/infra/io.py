# Copyright (C) 2026 Mason 朱懿
"""文件读写与查找：只按给定路径操作，是否位于工作目录内由调用方按需校验。"""
import os
from pathlib import Path
from typing import TextIO, cast

from .paths import md_dir, workspace_dir

__all__ = [
    "find_images", "find_json_files", "find_latest_md", "get_file_object",
    "unique_path",
]


def get_file_object(file_path: str,
                    mode: str="a",
                    encoding: str="utf-8"
                    ) -> TextIO:
    """
    传入一个文件路径字符串。
    如果路径不存在，则创建对应的目录和空文件。
    最后返回一个按给定 mode 打开的文件对象（默认追加模式，不清空已有内容）。
    路径是否位于工作目录内由调用方按需校验，本函数不做限制。
    """
    # 获取文件所在目录
    directory = os.path.dirname(file_path)
    # 如果目录非空且不存在，则递归创建目录
    if directory and not os.path.exists(directory):
        os.makedirs(directory, exist_ok=True)

    # 如果文件不存在，则创建一个空文件
    if not os.path.exists(file_path):
        # 使用 'w' 模式创建空文件后立即关闭
        with open(file_path, 'w', encoding=encoding):
            pass

    # 按调用方指定的 mode 打开文件；mode 是运行时字符串，类型上统一视为文本流
    return cast(TextIO, open(file_path, mode, encoding=encoding))


def find_images(path: str) -> list[str]:
    """返回 path 目录下一层的所有图片文件路径（不递归）

    :param path: 目录路径
    :return: 图片路径列表（字符串）
    """
    img_exts: set[str] = {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp", ".tif", ".tiff", ".svg", ".ico", ".heic", ".avif"}

    p = Path(path)
    if not p.is_dir():
        raise NotADirectoryError(f"不是有效目录: {path}")

    return [
        str(f)
        for f in p.iterdir()
        if f.is_file() and f.suffix.lower() in img_exts
    ]


def find_json_files(path: str) -> list[str]:
    """返回 path 目录下一层的所有 .json 文件路径（不递归），按文件名排序。

    目录不存在时返回空列表：首次识别前 data/json 还没建，调用方不必先判断。
    :param path: 目录路径
    :return: json 路径列表（字符串）
    """
    p = Path(path)
    if not p.is_dir():
        return []
    return sorted(
        str(f)
        for f in p.iterdir()
        if f.is_file() and f.suffix.lower() == ".json"
    )


def find_latest_md(exclude_dictation: bool = True) -> str | None:
    """返回 output/md 下最近修改的 md 路径；工作目录未设置或没有时返回 None。

    所有生成的 md 都落在 output/md，这里只扫这一个目录；默认跳过默写版
    （文件名含 _dictation），避免把生成结果当成故事原文。修改时间相同时按
    路径排序，保证每次选到的是同一个文件。
    """
    if not workspace_dir():
        return None
    root = md_dir()
    if not os.path.isdir(root):
        return None
    mds = []
    for name in os.listdir(root):
        if not name.lower().endswith(".md"):
            continue
        if exclude_dictation and "_dictation" in name:
            continue
        path = os.path.join(root, name)
        if os.path.isfile(path):
            mds.append(path)
    if not mds:
        return None
    return max(mds, key=lambda path: (os.path.getmtime(path), path))


def unique_path(path: str) -> str:
    """返回一个尚未被占用的路径，避免同名文件被覆盖。

    路径不存在时原样返回；已存在时在文件名后依次追加 _2、_3……
    :param path: 期望的路径
    :return: 可安全新建的路径
    """
    if not os.path.exists(path):
        return path
    base, ext = os.path.splitext(path)
    index = 2
    while os.path.exists(f"{base}_{index}{ext}"):
        index += 1
    return f"{base}_{index}{ext}"
