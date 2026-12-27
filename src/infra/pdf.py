# Copyright (C) 2026 Mason 朱懿
"""md → pdf 转换：md 统一放在 output/md，转换出的 pdf 统一写到 output/pdf；
pdfpecker 在函数内导入，不做 PDF 的流程不必拖入这个重量级依赖。"""
import logging
import os
import time
from datetime import datetime

from .io import MERGED_MD_PREFIX, get_file_object, unique_path
from .log import elapsed, timing_extra, ui_log
from .paths import ensure_in_workspace, md_dir, pdf_dir

__all__ = [
    "TABLE_STYLE_SHEET", "WRITING_STYLE_SHEET", "md_dir_to_pdf",
    "md_dir_to_single_pdf", "md_to_pdf",
]

_LOGGER = logging.getLogger(__name__)

# 表格版式：写作表达整理与故事末尾词汇清单共用（隐藏表头、四列两对、行不跨页）
TABLE_STYLE_SHEET = """
table {
  width: 100%;
  table-layout: fixed;
  border-collapse: collapse;
  margin: 0 0 10px 0;
}
thead, th { display: none; }
tr { page-break-inside: avoid; break-inside: avoid; }
td {
  width: 25%;
  padding: 4px 8px;
  vertical-align: top;
  border-bottom: 1px solid #d0d0d0;
  font-size: 11px;
}
td:nth-child(2) { border-right: 2px solid #888888; }
td:nth-child(2), td:nth-child(4) { padding-right: 12px; }
"""

# 写作表达整理 md 的完整样式：标题层级 + 共用表格样式
WRITING_STYLE_SHEET = """
h1 { font-size: 18px; text-align: center; margin: 0 0 10px 0; }
h2 { font-size: 14px; margin: 12px 0 6px 0; }
""" + TABLE_STYLE_SHEET


def _pdf_path_for(md_path: str) -> str:
    """由 md 文件名推出生效的 pdf 路径：output/pdf 下同名 .pdf。

        Args:
            md_path: md 文件路径。

        Returns:
            output/pdf 下与 md 同主名的 pdf 路径。
    """
    stem = os.path.splitext(os.path.basename(md_path))[0]
    return os.path.join(pdf_dir(), stem + ".pdf")


def md_to_pdf(md_path: str, extra_style_sheet: str = "") -> str:
    """将 md 文件转换为 pdf，返回 pdf 路径；md 必须位于工作目录内。

        pdf 固定写到 output/pdf，文件名与 md 一一对应（同名不同后缀）；
        extra_style_sheet 追加在中文样式之后，供特定版式（如写作表达、故事词汇表）覆盖。

        Args:
            md_path: 位于工作目录内的 md 文件路径。
            extra_style_sheet: 追加在中文样式之后的额外 CSS；为空时按文件名自动套用样式。

        Returns:
            生成的 pdf 文件路径；md 越界或不存在时抛异常。
    """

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
    # 批量转 PDF 等不带额外样式的调用也要保住写作整理与故事词汇表的版式：
    # writing_ 套完整写作样式，story_ 只套表格样式（不影响故事标题与正文排版）
    if not extra_style_sheet:
        name = os.path.basename(md_path)
        if name.startswith("writing_"):
            extra_style_sheet = WRITING_STYLE_SHEET
        elif name.startswith("story_"):
            extra_style_sheet = TABLE_STYLE_SHEET

    pdf_path = _pdf_path_for(md_path)
    os.makedirs(pdf_dir(), exist_ok=True)

    # 懒加载：只有真的要转 PDF 才需要这个依赖
    import pdfpecker

    started = time.perf_counter()
    _LOGGER.info("开始转换 PDF：%s → %s", md_path, pdf_path)
    style_sheet = (f"{cjk_style_sheet}\n{extra_style_sheet}"
                   if extra_style_sheet else cjk_style_sheet)
    try:
        with elapsed(f"PDF 转换：{os.path.basename(md_path)}"):
            pdfpecker.markdown_file_to_pdf(
                md_path,
                pdf_path,
                use_system_fonts=True,       # 允许按 font-family 查系统字体
                user_style_sheet=style_sheet,  # 正文与 code/pre 用同一套字体栈，附加样式在后
            )
    except Exception:
        _LOGGER.error("PDF 转换失败：%s → %s", md_path, pdf_path, exc_info=True)
        raise
    ui_log("PDF 已生成：%s（耗时 %.2f 秒）", pdf_path,
           time.perf_counter() - started)
    return pdf_path


def md_dir_to_pdf() -> tuple[list[str], list[str]]:
    """把 output/md 下所有 md 转成 output/pdf 下的同名 pdf，已存在的跳过。

        Returns:
            (新生成的 pdf 路径列表, 因已存在而跳过的 pdf 路径列表)，均按文件名排序；
            md 目录不存在或没有 md 时返回两个空列表。
    """
    started = time.perf_counter()
    md_root = md_dir()
    if not os.path.isdir(md_root):
        _LOGGER.debug("md 目录不存在，跳过批量转 PDF：%s", md_root)
        return [], []
    _LOGGER.info("开始批量转换 PDF：目录=%s", md_root)
    converted: list[str] = []
    skipped: list[str] = []
    for name in sorted(os.listdir(md_root)):
        if not name.lower().endswith(".md"):
            continue
        md_path = os.path.join(md_root, name)
        if not os.path.isfile(md_path):
            continue
        pdf_path = _pdf_path_for(md_path)
        if os.path.isfile(pdf_path):
            skipped.append(pdf_path)
            _LOGGER.debug("PDF 已存在，跳过：%s", pdf_path)
            continue
        converted.append(md_to_pdf(md_path))
    _LOGGER.info("批量转换 PDF 完成：新生成 %d 篇，跳过 %d 篇，耗时 %.2f 秒",
                 len(converted), len(skipped), time.perf_counter() - started,
                 extra=timing_extra())
    return converted, skipped


def md_dir_to_single_pdf() -> tuple[str, str] | None:
    """把 output/md 下所有 md 按文件名顺序合并成一个新 md 并转 PDF。

        历史合并产物（merged_ 前缀）不参与合并，避免重复嵌套；合并后的 md
        也落在 output/md，文件名带时间戳，重名由 unique_path 追加序号，不覆盖旧文件。

        Returns:
            (合并后的 md 路径, 对应 pdf 路径) 二元组；没有可合并内容时返回 None。
    """
    started = time.perf_counter()
    md_root = md_dir()
    if not os.path.isdir(md_root):
        _LOGGER.debug("md 目录不存在，跳过合并转 PDF：%s", md_root)
        return None
    parts: list[str] = []
    for name in sorted(os.listdir(md_root)):
        if not name.lower().endswith(".md") or name.startswith(MERGED_MD_PREFIX):
            continue
        md_path = os.path.join(md_root, name)
        if not os.path.isfile(md_path):
            continue
        with get_file_object(md_path, "r") as datafile:
            text = datafile.read().strip()
        if text:
            parts.append(text)
    if not parts:
        return None
    merged_path = unique_path(
        os.path.join(md_root, f"{MERGED_MD_PREFIX}{datetime.now():%Y%m%d_%H%M%S}.md"))
    with get_file_object(merged_path, "w") as datafile:
        datafile.write("\n\n---\n\n".join(parts) + "\n")
    ui_log("已合并 %d 篇 md：%s", len(parts), merged_path)
    _LOGGER.info("开始合并 md 转 PDF：%d 篇 → %s", len(parts), merged_path)
    pdf_path = md_to_pdf(merged_path)
    _LOGGER.info("合并 md 转 PDF 完成：%s → %s（耗时 %.2f 秒）",
                 merged_path, pdf_path, time.perf_counter() - started,
                 extra=timing_extra())
    return merged_path, pdf_path
