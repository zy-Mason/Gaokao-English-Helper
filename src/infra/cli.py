# Copyright (C) 2026 Mason 朱懿
"""命令行输入的小工具：统一输入归一化和正整数校验，供菜单和完整流程共用。"""
import unicodedata


def normalize_digits(text: str) -> str:
    """NFKC 归一化并去掉首尾空白：全角数字（９）、上标数字（²）都转成半角数字。"""
    return unicodedata.normalize("NFKC", text).strip()


def ask_positive_int(prompt: str) -> int:
    """交互读取一个正整数，输入不合法时重新询问。"""
    while True:
        text = normalize_digits(input(prompt))
        if text.isdigit() and int(text) > 0:
            return int(text)
        print("请输入一个正整数")


def ask_word_num() -> int:
    """交互读取故事要用的单词数量，保证是正整数。"""
    return ask_positive_int("请输入要取出的单词数量：")


def ask_story_count() -> int:
    """交互读取要并发生成的故事数量，保证是正整数。"""
    return ask_positive_int("请输入要并发生成的故事数量 n：")
