# Copyright (C) 2026 Mason 朱懿
"""md → pdf 转换：pdfpecker 在函数内导入，不做 PDF 的流程不必拖入这个重量级依赖。"""
import os

from .paths import ensure_in_workspace

__all__ = ["md_to_pdf"]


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

    # 懒加载：只有真的要转 PDF 才需要这个依赖
    import pdfpecker

    pdfpecker.markdown_file_to_pdf(
        md_path,
        pdf_path,
        use_system_fonts=True,              # 允许按 font-family 查系统字体
        user_style_sheet=cjk_style_sheet,  # 正文与 code/pre 用同一套字体栈
    )
    return pdf_path
