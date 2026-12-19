# Copyright (C) 2026 Mason 朱懿
"""md → pdf 转换：md 统一放在 output/md，转换出的 pdf 统一写到 output/pdf；
pdfpecker 在函数内导入，不做 PDF 的流程不必拖入这个重量级依赖。"""
import logging
import os
import time

from .paths import ensure_in_workspace, md_dir, pdf_dir

__all__ = ["md_dir_to_pdf", "md_to_pdf"]

_LOGGER = logging.getLogger(__name__)


def _pdf_path_for(md_path: str) -> str:
    """由 md 文件名推出生效的 pdf 路径：output/pdf 下同名 .pdf。"""
    stem = os.path.splitext(os.path.basename(md_path))[0]
    return os.path.join(pdf_dir(), stem + ".pdf")


def md_to_pdf(md_path: str) -> str:
    """将 md 文件转换为 pdf，返回 pdf 路径；md 必须位于工作目录内。

    pdf 固定写到 output/pdf，文件名与 md 一一对应（同名不同后缀）。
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

    pdf_path = _pdf_path_for(md_path)
    os.makedirs(pdf_dir(), exist_ok=True)

    # 懒加载：只有真的要转 PDF 才需要这个依赖
    import pdfpecker

    started = time.perf_counter()
    _LOGGER.info("开始转换 PDF：%s → %s", md_path, pdf_path)
    try:
        pdfpecker.markdown_file_to_pdf(
            md_path,
            pdf_path,
            use_system_fonts=True,              # 允许按 font-family 查系统字体
            user_style_sheet=cjk_style_sheet,  # 正文与 code/pre 用同一套字体栈
        )
    except Exception:
        _LOGGER.error("PDF 转换失败：%s → %s", md_path, pdf_path, exc_info=True)
        raise
    _LOGGER.info("PDF 已生成：%s（耗时 %.2f 秒）", pdf_path,
                 time.perf_counter() - started)
    return pdf_path


def md_dir_to_pdf() -> tuple[list[str], list[str]]:
    """把 output/md 下所有 md 转成 output/pdf 下的同名 pdf，已存在的跳过。

    返回 (新生成的 pdf 路径列表, 因已存在而跳过的 pdf 路径列表)，均按文件名排序；
    md 目录不存在或里面没有 md 时返回两个空列表。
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
                 len(converted), len(skipped), time.perf_counter() - started)
    return converted, skipped
