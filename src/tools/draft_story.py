# Copyright (C) 2026 Mason 朱懿
import os
from datetime import datetime
from typing import Any

from core.render import render
from core.schema import ITEMS_KEY, WordItem
from infra.io import get_file_object, unique_path
from infra.paths import output_dir
from llm.client import ask_ai_notool
from llm.prompts import story_maker


async def draft_story(top_items: list[WordItem], tag: str = "") -> str:
    """把选好的词条交给模型写成故事，落盘为 md，返回 md 路径。

    :param top_items: 已按分数排好序并截取的词条列表，形如 [{"en":"grassy","zh":"长满草的","score":9.5}]
    :param tag: 文件名后缀，并发生成多个故事时用序号区分，如 "_1"、"_2"
    :return: 生成的 md 文件路径
    """
    # 渲染成扁平文本，交给模型写故事
    text = render({ITEMS_KEY: top_items})
    messages: list[dict[str, Any]] = [
        {"role": "system", "content": story_maker},
        {"role": "user", "content": text},
    ]
    print("正在让模型写故事……")
    answer = await ask_ai_notool(messages, reasoning_effort="max")
    # 文件名带时间戳和序号；同名时由 unique_path 追加序号，不覆盖旧故事
    mdpath = unique_path(
        os.path.join(output_dir(), f"story_{datetime.now():%Y%m%d_%H%M%S}{tag}.md"))
    with get_file_object(mdpath, "w") as datafile:
        datafile.write(answer.content or "")
    print(f"Markdown 已保存：{mdpath}")
    return mdpath
