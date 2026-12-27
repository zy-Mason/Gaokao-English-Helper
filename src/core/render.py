# Copyright (C) 2026 Mason 朱懿
'''词条渲染：把词条 JSON 渲染成给模型看的扁平文本，以及 Markdown 表格与故事末尾词汇清单区块'''
import html
import re
from collections.abc import Mapping, Sequence
from typing import Any

from .schema import EN_KEY, ITEMS_KEY, SCORE_KEY, ZH_KEY

__all__ = [
    "append_story_vocab_section", "markdown_table", "render",
]

# 故事末尾词汇清单的标题格式，与写作表达章节标题同风格
_VOCAB_HEADING = "## 词汇清单（{} 条）"
# 清单表格的表头与对齐行，与写作表达整理保持一致
_TABLE_HEAD = "| 中文 | English | 中文 | English |"
_TABLE_ALIGN = "| :--- | ---: | :--- | ---: |"


def render(json: dict[str, Any]) -> str:
    """把词条库对象渲染成“英文 中文 分数”逐行拼接的扁平文本。

        Args:
            json: 包含 items 词条列表的词条库对象。

        Returns:
            每条词条按「英文 中文 分数」逐行拼接的文本；词条为空时返回空字符串。
    """
    items: list[dict[str, Any]] = json.get(ITEMS_KEY, [])
    result = ""
    for item in items:
        en = item.get(EN_KEY, "")
        zh = item.get(ZH_KEY, "")
        score = item.get(SCORE_KEY, "")
        result += f"{en} {zh} {score}\n"
    return result


def _cell(value: Any) -> str:
    """把单元格文本转义成不会破坏 Markdown 表格与原始 HTML 的单行文本。

        Args:
            value: 待写入表格单元格的原始值，可为 None。

        Returns:
            空白折叠为单个空格、转义 HTML 特殊字符与竖线后的单行文本。
    """
    text = re.sub(r"\s+", " ", str(value or "")).strip()
    text = html.escape(text, quote=False)
    return text.replace("|", "\\|")


def markdown_table(items: Sequence[Mapping[str, Any]]) -> str:
    """生成四列表格：左两列是一列（中文左对齐、英文右对齐），右两列是同结构的另一列。

        Args:
            items: 按中文和英文键给出的词条序列，每两项拼成一行。

        Returns:
            包含表头与对齐行的 Markdown 表格文本；词条数为奇数时末行右侧留空。
    """
    lines = [_TABLE_HEAD, _TABLE_ALIGN]
    for index in range(0, len(items), 2):
        cells = [_cell(items[index].get(ZH_KEY)), _cell(items[index].get(EN_KEY))]
        if index + 1 < len(items):
            cells.extend([_cell(items[index + 1].get(ZH_KEY)),
                          _cell(items[index + 1].get(EN_KEY))])
        else:
            cells.extend(["", ""])
        lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines)


def append_story_vocab_section(
        text: str, items: Sequence[Mapping[str, Any]]) -> str:
    """在故事 Markdown 末尾追加词汇清单表格；items 为空时原样返回。

        Args:
            text: 原始故事 Markdown 文本。
            items: 需要追加到末尾的词汇清单词条序列。

        Returns:
            末尾追加词汇清单标题与四列表格后的 Markdown 文本；items 为空时原样返回 text。
    """
    if not items:
        return text
    heading = _VOCAB_HEADING.format(len(items))
    section = f"{heading}\n\n{markdown_table(items)}"
    body = text.rstrip("\n")
    if not body:
        return section + "\n"
    return f"{body}\n\n{section}\n"
