# Copyright (C) 2026 Mason 朱懿
"""命令行输入的小工具：统一输入归一化和正整数校验，供菜单和完整流程共用。"""
import unicodedata

from .log import ui_log

__all__ = [
    "ask_positive_int", "ask_story_count", "ask_word_num", "ask_yes_no",
    "normalize_digits",
]


def normalize_digits(text: str) -> str:
    """NFKC 归一化并去掉首尾空白：全角数字（９）、上标数字（²）都转成半角数字。

        Args:
            text: 原始输入文本。

        Returns:
            NFKC 归一化并去首尾空白后的文本，全角与上标数字转为半角。
    """
    return unicodedata.normalize("NFKC", text).strip()


def ask_positive_int(prompt: str) -> int:
    """交互读取一个正整数，输入不合法时重新询问。

        Args:
            prompt: 提示用户输入的话术。

        Returns:
            用户输入的正整数；输入不合法时持续重问直到合法。
    """
    while True:
        text = normalize_digits(input(prompt))
        if text.isdigit() and int(text) > 0:
            return int(text)
        ui_log("请输入一个正整数")


def ask_word_num() -> int:
    """交互读取故事要用的单词数量，保证是正整数。

        Returns:
            用户输入的故事取词数量，为正整数。
    """
    return ask_positive_int("请输入要取出的单词数量：")


def ask_yes_no(prompt: str) -> bool:
    """交互确认 yes/no：只认 y / yes / 是，其余（含直接回车）都算否。

        Args:
            prompt: 确认问题文案。

        Returns:
            输入为 y、yes 或是时返回 True，其余情况返回 False。
    """
    answer = normalize_digits(input(f"{prompt} [y/N]：")).lower()
    return answer in {"y", "yes", "是"}


def ask_story_count(limit: int) -> int:
    """交互读取要并发生成的故事数量，保证是正整数。

        超过并发上限 limit 时要求二次确认，拒绝则重新输入：超出的篇数只能排队
        分批生成并产生相应费用，别让一次误输入直接跑出大量模型调用。

        Args:
            limit: 并发上限，由调用方传入（infra 层不反向依赖 flows）。

        Returns:
            用户输入的故事数量；超过 limit 且经二次确认时也返回该值。
    """
    while True:
        count = ask_positive_int("请输入要并发生成的故事数量 n：")
        if count <= limit:
            return count
        ui_log("并发上限 %d 篇，%d 篇会排队分批生成，并产生相应费用", limit, count)
        if ask_yes_no("确定继续吗？"):
            return count
