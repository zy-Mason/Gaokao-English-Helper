# Copyright (C) 2026 Mason 朱懿
"""词条数据结构与 JSON 契约的唯一定义点。

词条（WordItem）形如 {"en": "英文", "zh": "中文", "score": 8.5 | None, "tag": "practical" | None}，
词条库文件形如 {"items": [WordItem, ...]}；故事数据文件形如
{"story": "纯故事原文", "items": [{"en": "英文", "zh": "中文"}, ...]}。
键名与模型返回的容错解析集中在这里，本模块不依赖文件系统；
文件读写见 core/store.py，提示词的 JSON 格式说明见 llm/prompts.py，须与此处人工同步。
"""
import json
from typing import Any, Final, Mapping, TypedDict, cast

__all__ = [
    "EN_KEY", "ITEMS_KEY", "SCORE_KEY", "STORY_KEY", "TAG_KEY", "TAG_VALUES",
    "ZH_KEY", "WordItem", "has_score", "has_tag", "loads_object", "new_item",
    "normalize_tag",
]

# Final 让 mypy 推断出 Literal 类型，TypedDict 的 .get(KEY) 才合法
STORY_KEY: Final = "story"
ITEMS_KEY: Final = "items"
EN_KEY: Final = "en"
ZH_KEY: Final = "zh"
SCORE_KEY: Final = "score"
TAG_KEY: Final = "tag"
# writing_picker 允许的标签取值，非法值视为未打标签
TAG_VALUES: Final = ("practical", "continuation", "both", "unimportant")


class WordItem(TypedDict):
    """一条词条：en 英文，zh 中文，score 重要性分数，tag 写作分类标签（None 表示未打标签）。"""
    en: str
    zh: str
    score: float | None
    tag: str | None


def new_item(en: str, zh: str) -> WordItem:
    """创建一条新词条，初始为未打分、未打标签（score 与 tag 为 None）。

        Args:
            en: 英文词条。
            zh: 对应的中文释义。

        Returns:
            含 en、zh、score、tag 四个键的新词条字典。
    """
    return cast(WordItem, {EN_KEY: en, ZH_KEY: zh, SCORE_KEY: None, TAG_KEY: None})


def has_score(item: Mapping[str, Any]) -> bool:
    """判断词条是否已有合法分数；rank 的跳过逻辑与 clear 的统计逻辑共用，保证语义一致。

        Args:
            item: 待检查的词条字典。

        Returns:
            score 为整数或浮点数时返回 True，否则返回 False。
    """
    return isinstance(item.get(SCORE_KEY), (int, float))


def normalize_tag(value: Any) -> str:
    """把标签值规范成去首尾空白的小写字符串；None 或空值返回空串。

        Args:
            value: 待规范化的标签值，可为 None 或任意类型。

        Returns:
            去首尾空白并转为小写的标签字符串；value 为空时返回空字符串。
    """
    return str(value or "").strip().lower()


def has_tag(item: Mapping[str, Any]) -> bool:
    """判断词条是否已有合法标签；大小写与首尾空白不敏感，非法或缺失视为未打标签。

        Args:
            item: 待检查的词条字典。

        Returns:
            规范化后的 tag 属于 TAG_VALUES 时返回 True，否则返回 False。
    """
    return normalize_tag(item.get(TAG_KEY)) in TAG_VALUES


def loads_object(text: str) -> dict[str, Any]:
    """容错解析模型返回：忽略代码围栏等前后缀，截取最外层 JSON 对象。

        Args:
            text: 模型返回的原始文本，可能带代码围栏或其他前后缀。

        Returns:
            从第一个左花括号到最后一个右花括号之间解析出的 JSON 对象；
            找不到对象或 JSON 语法非法时抛 ValueError。
    """
    start = text.find("{")
    end = text.rfind("}")
    if start == -1 or end <= start:
        raise ValueError(f"模型没有返回 JSON 对象：{text[:200]}")
    return cast(dict[str, Any], json.loads(text[start:end + 1]))
