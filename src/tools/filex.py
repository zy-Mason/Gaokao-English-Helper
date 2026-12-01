# Copyright (C) 2026 Mason 朱懿
import os
from pathlib import Path
from typing import TextIO, cast

import pdfpecker

# 工作目录：main 启动时交互设置，images/data/output 都归到它下面
_WORKSPACE = ""


def set_workspace(path: str) -> str:
    """设置工作目录并返回其绝对路径；目录不存在或缺 images 文件夹时抛异常，由调用方提示重输。

    data、output 不要求预先存在，运行时由调用方创建。
    :return: 绝对路径字符串
    """
    global _WORKSPACE
    abs_path = os.path.abspath(path)
    if not os.path.isdir(abs_path):
        raise NotADirectoryError(f"目录不存在：{abs_path}")
    if not os.path.isdir(os.path.join(abs_path, "images")):
        raise FileNotFoundError(f"工作目录下没有 images 文件夹：{abs_path}，请先创建 images 文件夹")
    _WORKSPACE = abs_path
    return abs_path


def workspace_dir() -> str:
    """当前工作目录；未设置时返回空串，路径按相对当前目录处理。"""
    return _WORKSPACE


def images_dir() -> str:
    """工作目录下的图片根目录。"""
    return os.path.join(workspace_dir(), "images")


def data_dir() -> str:
    """工作目录下的 data 目录，存放词条库。"""
    return os.path.join(workspace_dir(), "data")


def json_dir() -> str:
    """词条库目录：data/json，只存放唯一的 words.json。"""
    return os.path.join(data_dir(), "json")


def words_json_path() -> str:
    """唯一词条库路径：data/json/words.json。

    必须在 set_workspace 之后调用：路径随工作目录变化，不能存成模块级常量。
    """
    return os.path.join(json_dir(), "words.json")


def output_dir() -> str:
    """工作目录下的 output 目录，存放故事 md/pdf。"""
    return os.path.join(workspace_dir(), "output")


def is_in_workspace(path: str) -> bool:
    """判断路径是否位于工作目录内；未设置工作目录时不限制，视为在范围内。"""
    root = workspace_dir()
    if not root:
        return True
    # Windows 路径大小写不敏感，统一 normcase 后比较前缀
    root_n = os.path.join(os.path.normcase(os.path.abspath(root)), "")
    path_n = os.path.normcase(os.path.abspath(path))
    return path_n == root_n.rstrip(os.sep) or path_n.startswith(root_n)


def ensure_in_workspace(path: str, what: str = "路径") -> str:
    """校验路径位于工作目录内并返回其绝对路径；越界抛 ValueError。

    :param path: 待校验路径，可以是相对路径
    :param what: 出错提示里的路径类型，如“md 路径”“图片路径”
    """
    abs_path = os.path.abspath(path)
    if not is_in_workspace(abs_path):
        raise ValueError(f"{what}必须位于工作目录内：{abs_path}（工作目录：{workspace_dir()}）")
    return abs_path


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


def find_latest_md(exclude_dictation: bool = True) -> str | None:
    """返回工作目录下最近修改的 md 路径；没有时返回 None。

    递归扫描工作目录（含 output 等子目录）；默认跳过默写版（文件名含
    _dictation），避免把生成结果当成故事原文。修改时间相同时按路径排序，
    保证每次选到的是同一个文件。
    """
    root = workspace_dir()
    if not root or not os.path.isdir(root):
        return None
    mds = []
    for dirpath, _, filenames in os.walk(root):
        for name in filenames:
            if not name.lower().endswith(".md"):
                continue
            if exclude_dictation and "_dictation" in name:
                continue
            mds.append(os.path.join(dirpath, name))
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


def md_to_pdf(md_path: str) -> str:
    """将 md 文件转换为 pdf，返回 pdf 路径；md 必须位于工作目录内。"""

    # 按 Linux → Windows → macOS 顺序回退；找不到会自动跳过下一个，
    # 英文族名 + 中文别名都列，提高各系统字体枚举命中率。
    # 如需再补，可加 "Source Han Sans SC","DengXian","SimSun","宋体",
    # "Arial Unicode MS" 等标准族名，未命中不会报错。

    # noinspection SpellCheckingInspection
    cjk_style_sheet = """
    * { font-family: "Noto Sans CJK SC", "Microsoft YaHei", "微软雅黑",
                    "PingFang SC", "苹方-简", "Hiragino Sans GB", "Heiti SC",
                    "WenQuanYi Micro Hei", "SimHei", sans-serif; }
    code, pre, pre *, code *, tt, kbd, samp {
      font-family: "Noto Sans CJK SC", "Microsoft YaHei", "微软雅黑",
                   "PingFang SC", "苹方-简", "Hiragino Sans GB", "Heiti SC",
                   "WenQuanYi Micro Hei", "SimHei", monospace !important;
    }
    """
    md_path = ensure_in_workspace(md_path, "md 路径")
    if not os.path.isfile(md_path):
        raise FileNotFoundError(f"文件不存在: {md_path}")

    base, _ = os.path.splitext(md_path)
    pdf_path = base + ".pdf"

    pdfpecker.markdown_file_to_pdf(
        md_path,
        pdf_path,
        use_system_fonts=True,              # 允许按 font-family 查系统字体
        user_style_sheet=cjk_style_sheet,  # 正文与 code/pre 用同一套字体栈
    )
    return pdf_path