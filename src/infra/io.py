# Copyright (C) 2026 Mason 朱懿
"""文件读写与查找：只按给定路径操作，是否位于工作目录内由调用方按需校验。"""
import codecs
import json
import os
import shutil
import tempfile
import time
from pathlib import Path
from typing import Any, TextIO, cast

from .log import ui_log
from .paths import md_dir, workspace_dir

__all__ = [
    "IMAGE_EXTS", "MERGED_MD_PREFIX", "TEXT_EXTS", "copy_sources",
    "find_images", "find_json_files", "find_latest_md", "find_sources",
    "find_story_mds", "find_texts", "get_file_object", "read_json",
    "read_text_file", "unique_path",
]

# 合并全部 md 的产物文件名前缀：再次合并时跳过它，避免把历史合并结果重复拼进去
MERGED_MD_PREFIX = "merged_"
# 素材目录受支持的图片后缀（按小写比较）
IMAGE_EXTS: frozenset[str] = frozenset({
    ".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp",
    ".tif", ".tiff", ".svg", ".ico", ".heic", ".avif",
})
# 素材目录受支持的纯文本后缀（按小写比较）
TEXT_EXTS: frozenset[str] = frozenset({".txt", ".md"})


def get_file_object(file_path: str,
                    mode: str="a",
                    encoding: str="utf-8"
                    ) -> TextIO:
    """传入一个文件路径字符串。

        如果路径不存在，则创建对应的目录和空文件。
        最后返回一个按给定 mode 打开的文件对象（默认追加模式，不清空已有内容）。
        路径是否位于工作目录内由调用方按需校验，本函数不做限制。

        Args:
            file_path: 目标文件路径字符串，父目录与文件不存在时自动创建。
            mode: 文件打开模式，默认追加模式 a。
            encoding: 文本编码，默认 utf-8。

        Returns:
            按给定 mode 与 encoding 打开的文本文件对象。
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


def read_json(path: str) -> Any:
    """读取 UTF-8（兼容 BOM）JSON 文件并返回解析结果；是否为工作目录内的文件由调用方校验。

        Args:
            path: 待读取的 JSON 文件路径。

        Returns:
            解析得到的 JSON 值（对象、数组、字符串等）。

        Raises:
            OSError: 文件不存在或不可读时抛出。
            ValueError: JSON 语法错误时抛出 json.JSONDecodeError。
    """
    with open(path, "r", encoding="utf-8-sig") as datafile:
        return json.load(datafile)


def _find_files(path: str, extensions: frozenset[str]) -> list[str]:
    """返回目录下一层后缀受支持的文件路径列表（不递归，按路径排序）。

        Args:
            path: 待扫描目录路径。
            extensions: 允许的小写后缀集合。

        Returns:
            受支持文件的绝对/原始路径列表；path 不是有效目录时抛 NotADirectoryError。
    """
    p = Path(path)
    if not p.is_dir():
        raise NotADirectoryError(f"不是有效目录: {path}")
    return sorted(
        str(f)
        for f in p.iterdir()
        if f.is_file() and f.suffix.lower() in extensions
    )


def find_images(path: str) -> list[str]:
    """返回 path 目录下一层的所有图片文件路径（不递归）。

        Args:
            path: 待扫描目录路径。

        Returns:
            按路径排序的受支持图片文件路径列表；path 不是有效目录时抛 NotADirectoryError。
    """
    return _find_files(path, IMAGE_EXTS)


def find_texts(path: str) -> list[str]:
    """返回 path 目录下一层的所有 txt/md 文本文件路径（不递归）。

        Args:
            path: 待扫描目录路径。

        Returns:
            按路径排序的受支持文本文件路径列表；path 不是有效目录时抛 NotADirectoryError。
    """
    return _find_files(path, TEXT_EXTS)


def find_sources(path: str) -> list[str]:
    """返回 path 目录下一层的全部素材文件（图片与 txt/md，不递归）。

        Args:
            path: 待扫描目录路径。

        Returns:
            按路径排序的受支持素材文件路径列表；path 不是有效目录时抛 NotADirectoryError。
    """
    return _find_files(path, IMAGE_EXTS | TEXT_EXTS)


def read_text_file(path: str) -> str:
    """读取 txt/md 文本文件，自动处理 BOM 与常见中文编码并统一换行符。

        先按 UTF-8 BOM / UTF-16 BOM 解码，无 BOM 时先试 UTF-8，再回退 GB18030；
        全部失败时抛 ValueError 由调用方按单文件失败处理。

        Args:
            path: 待读取的文本文件路径。

        Returns:
            解码后的文本，换行符统一为 LF；文件为空时返回空字符串。

        Raises:
            OSError: 文件不存在或不可读时抛出。
            ValueError: 所有候选编码均无法解码时抛出。
    """
    with open(path, "rb") as stream:
        raw = stream.read()
    try:
        if raw.startswith(codecs.BOM_UTF8):
            text = raw.decode("utf-8-sig")
        elif raw.startswith((codecs.BOM_UTF16_LE, codecs.BOM_UTF16_BE)):
            text = raw.decode("utf-16")
        else:
            try:
                text = raw.decode("utf-8")
            except UnicodeDecodeError:
                text = raw.decode("gb18030")
    except UnicodeDecodeError as exc:
        raise ValueError(f"无法识别文本编码（已尝试 UTF-8、UTF-16、GB18030）：{path}") from exc
    return text.replace("\r\n", "\n").replace("\r", "\n")


def copy_sources(source_dir: str, dest_dir: str,
                 include_text: bool = True) -> list[str]:
    """把 source_dir 下一层的受支持素材复制进 dest_dir，返回复制后的目标路径列表。

        默认复制图片与 txt/md（不递归，保留原文件名与修改时间）；include_text 为 False
        时只复制图片，供旧版 image_source 兼容使用（COMPAT-2.0(legacy-headless-image-source)，2.0 移除该参数）。
        目标目录不存在时自动创建，已存在时同名文件覆盖；复制先落到同级的临时目录，
        目标目录不存在时全部成功后才整体改名移入，中途失败不会留下半截素材或空目录；
        目标目录已存在时逐个覆盖同名文件，中途失败可能已覆盖部分文件。

        Args:
            source_dir: 素材来源目录路径。
            dest_dir: 目标素材目录路径。
            include_text: 是否复制 txt/md 文本，默认 True；False 时只复制图片。

        Returns:
            复制后的目标素材路径列表；源目录无效时抛 NotADirectoryError，复制失败抛 OSError。
    """
    started = time.perf_counter()
    # COMPAT-2.0(legacy-headless-image-source): include_text=False 只复制图片，2.0 移除该参数
    sources = find_sources(source_dir) if include_text else find_images(source_dir)
    dest_abs = os.path.abspath(dest_dir)
    parent = os.path.dirname(dest_abs)
    os.makedirs(parent, exist_ok=True)
    staging = tempfile.mkdtemp(prefix=".copy_sources_", dir=parent)
    try:
        for source in sources:
            shutil.copy2(source, os.path.join(staging, os.path.basename(source)))
        if not os.path.exists(dest_abs):
            # 目标目录还不存在：整体改名一次到位，失败时目标目录不会出现
            os.replace(staging, dest_abs)
            staging = ""
        else:
            for name in os.listdir(staging):
                os.replace(os.path.join(staging, name), os.path.join(dest_abs, name))
    finally:
        if staging:
            shutil.rmtree(staging, ignore_errors=True)
    ui_log("已复制 %d 个素材：%s → %s（耗时 %.2f 秒）", len(sources),
           source_dir, dest_abs, time.perf_counter() - started)
    return [os.path.join(dest_abs, os.path.basename(source)) for source in sources]


def find_json_files(path: str) -> list[str]:
    """返回 path 目录下一层的所有 .json 文件路径（不递归），按文件名排序。

        目录不存在时返回空列表：首次识别前 data/json 还没建，调用方不必先判断。

        Args:
            path: 待扫描目录路径。

        Returns:
            按文件名排序的 .json 文件路径列表；目录不存在时返回空列表。
    """
    p = Path(path)
    if not p.is_dir():
        return []
    return sorted(
        str(f)
        for f in p.iterdir()
        if f.is_file() and f.suffix.lower() == ".json"
    )


def _is_story_md_name(name: str) -> bool:
    """文件名是否为故事 md：排除默写版、写作表达整理与合并产物。

        Args:
            name: 待判断的文件名。

        Returns:
            属于故事 md 时返回 True，属于默写版、写作整理或合并产物时返回 False。
    """
    return (name.lower().endswith(".md")
            and "_dictation" not in name
            and not name.startswith("writing_")
            and not name.startswith(MERGED_MD_PREFIX))


def find_story_mds() -> list[str]:
    """返回 output/md 下所有故事 md 路径（按文件名排序）；没有时返回空列表。

        与 find_latest_md 使用同一套排除规则：跳过默写版、写作表达整理与合并产物。

        Returns:
            按文件名排序的故事 md 路径列表；未设置工作目录或 md 目录不存在时返回空列表。
    """
    if not workspace_dir():
        return []
    root = md_dir()
    if not os.path.isdir(root):
        return []
    found: list[str] = []
    for name in sorted(os.listdir(root)):
        if not _is_story_md_name(name):
            continue
        path = os.path.join(root, name)
        if os.path.isfile(path):
            found.append(path)
    return found


def find_latest_md(exclude_dictation: bool = True) -> str | None:
    """返回 output/md 下最近修改的 md 路径；工作目录未设置或没有时返回 None。

        默认跳过默写版、写作表达整理与合并产物，避免把生成结果当成故事原文；
        修改时间相同时按路径排序，保证每次选到的是同一个文件。

        Args:
            exclude_dictation: 是否排除默写版、写作整理与合并产物，默认 True。

        Returns:
            最近修改的 md 路径；工作目录未设置或没有符合条件的文件时返回 None。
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
        if exclude_dictation and not _is_story_md_name(name):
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

        Args:
            path: 期望的文件路径。

        Returns:
            尚未被占用的文件路径；原路径已存在时追加递增序号。
    """
    if not os.path.exists(path):
        return path
    base, ext = os.path.splitext(path)
    index = 2
    while os.path.exists(f"{base}_{index}{ext}"):
        index += 1
    return f"{base}_{index}{ext}"
