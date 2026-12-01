# Copyright (C) 2026 Mason 朱懿
import asyncio
import os
import random

from core.schema import (
    EN_KEY,
    ITEMS_KEY,
    SCORE_KEY,
    ZH_KEY,
    WordItem,
    has_score,
    load_items,
    loads_object,
    new_item,
    save_items,
)
from infra.cli import ask_story_count, ask_word_num
from infra.io import find_images
from infra.paths import images_dir, words_json_path
from infra.pdf import md_to_pdf
from llm.retry import retry_failed

from .dsocr import dsocr
from .draft_story import draft_story
from .rank import rank_json
from .word_jsoner import aijsoner

# 同时处理的图片数，避免一次性发出过多请求
IMAGE_CONCURRENCY = 50
# 单张图片识别的最大尝试次数（含首次），失败的图片会自动重试
IMAGE_MAX_ATTEMPTS = 3
# 同时生成的故事数上限，太高容易触发接口限流
STORY_CONCURRENCY = 10

async def process_images(picpath: str) -> list[WordItem]:
    """识别一张图片并返回新词条（WordItem 列表，见 schema.py）"""
    print(f"开始识别图片：{picpath}")
    raw_word: str = await dsocr(picpath)
    print(f"开始转为json：{picpath}")
    json_word: str = await aijsoner(raw_word)
    # 新词条先标记为未打分（score 为 None），会交给 rank.rank_json 统一打分，保持词条 json 结构一致
    json_words: list[WordItem] = [new_item(item[EN_KEY], item[ZH_KEY])
                                  for item in loads_object(json_word)[ITEMS_KEY]]
    # loads_object(json_word)[ITEMS_KEY] 是 json_word 的 items 键的值，是一个列表
    # {"items": [{"en": "apple", "zh": "苹果"}, {"en": "banana", "zh": "香蕉"}]}

    print(f"{picpath} 识别出 {len(json_words)} 条词条")
    return json_words

def save_words(json_words: list[WordItem], path: str) -> str:
    """path 是 json 文件路径
    把新词条追加进对应图片文件夹的词条 json 并返回文件路径。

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
    piclist : list[str] = find_images(image_dir) # 图片路径列表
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


async def rank_words() -> list[WordItem]:
    """给唯一词条库 words.json 中未打分的词条打分并写回，返回全部词条。"""
    jsonpath = words_json_path()
    if not os.path.isfile(jsonpath):
        print(f"{jsonpath} 不存在，请先识别图片")
        return []
    print(f"读取词条库：{jsonpath}")
    return await rank_json(jsonpath)


def pick_by_score(items: list[WordItem], pool_num: int, pick_num: int) -> list[WordItem]:
    """按分数分配概率，从分数最高的 pool_num 个词条中抽取 pick_num 个。

    分数越高被抽中的概率越大，抽样不放回；分数全为 0 时退化成等概率。
    :return: 抽中的词条，按分数从高到低排列
    """
    pool = sorted(items, key=lambda item: item.get(SCORE_KEY) or 0, reverse=True)[:pool_num]
    pick_num = min(pick_num, len(pool))
    weights: list[float] = [item.get(SCORE_KEY) or 0 for item in pool]
    indexes = list(range(len(pool)))
    picked: list[WordItem] = []
    for _ in range(pick_num):
        current = [weights[i] for i in indexes]
        # 没有正分数时不能用全 0 权重，改为等概率抽取
        chosen = random.choices(indexes, weights=current if sum(current) > 0 else None, k=1)[0]
        indexes.remove(chosen)
        picked.append(pool[chosen])
    return sorted(picked, key=lambda item: item.get(SCORE_KEY) or 0, reverse=True)


def select_items(items: list[WordItem], word_num: int,
                 pool_num: int | None = None) -> list[WordItem]:
    """按取词方式选出要写进故事的词条。

    pool_num 为空时取分数最高的 word_num 个；指定时按分数分配概率抽取
    word_num 个。没有分数的按 0 处理。
    """
    if pool_num is None:
        return sorted(items, key=lambda item: item.get(SCORE_KEY) or 0, reverse=True)[:word_num]
    return pick_by_score(items, pool_num, word_num)


async def make_stories(word_num: int, pool_num: int | None = None,
                       count: int = 1) -> list[str]:
    """并发生成 count 个故事，返回成功落盘的 md 路径列表。

    每个故事单独选词：pool_num 为空时都取分数最高的 word_num 个，
    指定时各自按分数概率从最高的 pool_num 个里抽取 word_num 个。
    词条来自唯一词条库 words.json，还没有分数时会顺带补打分。
    单个故事失败只打印原因，不影响其它故事。
    """
    items = await rank_words()
    if not items:
        print("词条库里没有可用的词条，请先识别图片再生成故事")
        return []
    count = max(1, count)
    # 信号量控制实际并发数，避免一次发出过多写故事请求
    semaphore = asyncio.Semaphore(STORY_CONCURRENCY)

    async def run(index: int) -> str:
        top_items = select_items(items, word_num, pool_num)
        if pool_num is None:
            how = f"取分数最高的 {len(top_items)} 个"
        else:
            how = (f"从分数最高的 {min(pool_num, len(items))} 个里"
                   f"按分数概率抽 {len(top_items)} 个")
        print(f"[{index}/{count}] 共 {len(items)} 个词条，{how}生成故事")
        async with semaphore:
            # 多篇时用序号做文件名后缀，避免并发生成写同一个文件
            tag = "" if count == 1 else f"_{index}"
            return await draft_story(top_items, tag)

    results = await asyncio.gather(*(run(index) for index in range(1, count + 1)),
                                   return_exceptions=True)
    mdpaths: list[str] = []
    for index, result in enumerate(results, 1):
        if isinstance(result, BaseException):
            print(f"[{index}/{count}] 故事生成失败：{result}")
        else:
            mdpaths.append(result)
    return mdpaths


def clear_scores() -> int:
    """把唯一词条库 words.json 中所有词条的分数置为 None，供重新打分；返回被清除的分数个数。"""
    jsonpath = words_json_path()
    items = load_items(jsonpath)
    if not items:
        print(f"{jsonpath} 为空，没有需要清除的分数")
        return 0
    cleared = 0
    for item in items:
        if has_score(item):
            cleared += 1
        item[SCORE_KEY] = None
    save_items(items, jsonpath)
    print(f"已清除 {cleared} 个词条的分数，写回：{jsonpath}")
    return cleared


async def main() -> None:
    """完整流程：识别图片 → 打分 → 询问篇数与词条数 → 并发生成 → 转 PDF。"""
    if not await recognize_images():
        return
    await rank_words()
    word_num = ask_word_num()
    count = ask_story_count()
    mdpaths = await make_stories(word_num, count=count)
    if not mdpaths:
        return
    # md_to_pdf 是同步阻塞调用，放进线程并并发转换多个 PDF
    pdfpaths = await asyncio.gather(
        *(asyncio.to_thread(md_to_pdf, path) for path in mdpaths))
    for pdfpath in pdfpaths:
        print(f"PDF 已生成：{pdfpath}")






