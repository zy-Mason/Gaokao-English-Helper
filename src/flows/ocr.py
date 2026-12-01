# Copyright (C) 2026 Mason 朱懿
"""图片识别流程：图片 → 文字 → 词条 → 写入唯一词条库。

dsocr 把图片转成文字，aijsoner 把文字转成词条 JSON，两步都是单次模型调用；
process_images 把两步串成一条链，recognize_images 负责并发、重试与落盘。
"""
import asyncio
from typing import Any

from core.schema import EN_KEY, ITEMS_KEY, ZH_KEY, WordItem, loads_object, new_item
from core.store import load_items, save_items
from infra.io import find_images
from infra.paths import images_dir, words_json_path
from llm.client import ask_ai_notool, image_to_base64
from llm.prompts import jsoner, ocrer
from llm.retry import retry_failed

# 同时处理的图片数，避免一次性发出过多请求
IMAGE_CONCURRENCY = 50
# 单张图片识别的最大尝试次数（含首次），失败的图片会自动重试
IMAGE_MAX_ATTEMPTS = 3


async def dsocr(image_path: str) -> str:
    """传入一个图片路径，返回图片中的文字。记得await"""
    # 读图是同步 IO，放线程里避免阻塞事件循环
    b64 = await asyncio.to_thread(image_to_base64, image_path)
    messages: list[dict[str, Any]] = [
        {"role": "system", "content": ocrer},
        {"role": "user",
        "content": [
            {"type": "text", "text": "这张图片里有什么？"},
            {"type": "image_url",
            "image_url": {"url": f"data:image/jpeg;base64,{b64}"},
            },
        ],
        }
    ]
    answer = await ask_ai_notool(messages, reasoning_effort="low")
    return answer.content or ""


async def aijsoner(text: str) -> str:
    """返回一个字符串，为 {"items": [{"en", "zh"}, ...]} 的 JSON；结构定义见 core/schema.py"""
    messages: list[dict[str, Any]] = [
        {"role": "system", "content": jsoner}, {"role": "user", "content": text}]
    answer = await ask_ai_notool(messages, response_format="json_object", reasoning_effort="low")
    return answer.content or ""


async def process_images(picpath: str) -> list[WordItem]:
    """识别一张图片并返回新词条（WordItem 列表，见 core/schema.py）"""
    print(f"开始识别图片：{picpath}")
    raw_word: str = await dsocr(picpath)
    print(f"开始转为json：{picpath}")
    json_word: str = await aijsoner(raw_word)
    # 新词条先标记为未打分（score 为 None），交给 flows.rank 统一打分，保持词条结构一致
    json_words: list[WordItem] = [new_item(item[EN_KEY], item[ZH_KEY])
                                  for item in loads_object(json_word)[ITEMS_KEY]]
    # loads_object(json_word)[ITEMS_KEY] 是 json_word 的 items 键的值，是一个列表
    # {"items": [{"en": "apple", "zh": "苹果"}, {"en": "banana", "zh": "香蕉"}]}

    print(f"{picpath} 识别出 {len(json_words)} 条词条")
    return json_words


def save_words(json_words: list[WordItem], path: str) -> str:
    """把新词条追加进词条库并返回文件路径。

    同步阻塞执行，“读-追加-写”中间没有 await，在单个事件循环内不会被
    其它协程打断；若将来改为异步/多线程写入，需自行加锁串行化。
    """
    former_words = load_items(path)
    return save_items(former_words + json_words, path)


async def recognize_dir(image_dir: str, jsonpath: str) -> int:
    """识别单个图片文件夹里的全部图片，每张识别完立即追加写入 json。

    单张图片失败会自动重试，最多 IMAGE_MAX_ATTEMPTS 次；仍失败的跳过，
    不影响其它图片。save_words 是同步阻塞调用、中间没有 await，
    事件循环不会在“读-追加-写”中间切换，写入天然串行，无需加锁。
    :return: 本次写入的词条总数
    """
    piclist: list[str] = find_images(image_dir)  # 图片路径列表
    total = len(piclist)
    semaphore = asyncio.Semaphore(IMAGE_CONCURRENCY)

    async def recognize(index: int, picpath: str) -> int:
        async with semaphore:
            print(f"[{index}/{total}] 正在识别图片：{picpath}")
            json_words = await process_images(picpath)
        if not json_words:
            return 0
        # 识别完一张立即落盘；同步阻塞写入不会被其它协程打断，无需加锁
        save_words(json_words, jsonpath)
        print(f"[{index}/{total}] 已写入 {len(json_words)} 条词条：{jsonpath}")
        return len(json_words)

    # 多张图片并发识别，识别完一张立即落盘；失败的收集后重试
    successes = await retry_failed(
        list(enumerate(piclist, 1)),
        lambda task: recognize(*task),
        IMAGE_MAX_ATTEMPTS, label="识别",
        describe=lambda task: f"[{task[0]}/{total}] {task[1]}")
    return sum(result for _, result in successes)


async def recognize_images() -> str | None:
    """识别工作目录 images 下的全部图片，追加写入唯一词条库 words.json。

    每张图片识别完就立即写入，不必等全部识别结束；重复识别只追加，
    不会覆盖已有词条。没有识别到任何词条时返回 None。
    """
    image_dir = images_dir()
    jsonpath = words_json_path()
    print(f"识别图片目录：{image_dir} → {jsonpath}")
    try:
        saved = await recognize_dir(image_dir, jsonpath)
    except NotADirectoryError:
        print(f"images 目录不存在：{image_dir}")
        return None
    if not saved:
        print("没有识别出任何词条（images 为空或识别失败），未写入 json")
        return None
    print(f"共 {saved} 条词条已追加进：{jsonpath}")
    return jsonpath
