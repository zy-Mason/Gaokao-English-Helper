# Copyright (C) 2026 Mason 朱懿
from .console import ask_story_count, ask_word_num
from .filex import (find_images, find_image_dirs, image_dir_to_json_path,
                    ensure_in_workspace, images_dir, json_dir, list_json_files,
                    md_to_pdf)
from .dsocr import dsocr
from .word_jsoner import aijsoner
from .schema import (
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
from .rank import rank_json
from .draft_story import draft_story
import os
import random
import asyncio

# 同时处理的图片数，避免一次性发出过多请求
IMAGE_CONCURRENCY = 50
# 单张图片识别的最大尝试次数（含首次），失败的图片会自动重试
IMAGE_MAX_ATTEMPTS = 3
# 同时生成的故事数上限，太高容易触发接口限流
STORY_CONCURRENCY = 10

async def process_images(picpath):
    """识别一张图片并写入新词条（WordItem 列表，见 schema.py）"""
    print(f"开始识别图片：{picpath}")
    raw_word : str = await dsocr(picpath)
    print(f"开始转为json：{picpath}")
    json_word : str = await aijsoner(raw_word)
    # 新词条先标记为未打分（score 为 None），会交给 rank.rank_json 统一打分，保持词条 json 结构一致
    json_words : list[WordItem] = [new_item(item[EN_KEY], item[ZH_KEY])
                  for item in loads_object(json_word)[ITEMS_KEY]]
    #loads_object(json_word)[ITEMS_KEY]是json_word的items键的值，是一个列表
    #{"items": [{"en": "apple", "zh": "苹果"}, {"en": "banana", "zh": "香蕉"}]}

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

    async def recognize(index, picpath):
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
    saved = 0
    pending = list(enumerate(piclist, 1))
    attempt = 1
    while pending and attempt <= IMAGE_MAX_ATTEMPTS:
        results = await asyncio.gather(
            *(recognize(index, picpath) for index, picpath in pending), #此处使用recognize函数
            return_exceptions=True)
        failed = []
        for (index, picpath), result in zip(pending, results):
            if isinstance(result, BaseException):
                print(f"[{index}/{total}] 识别失败（第 {attempt}/{IMAGE_MAX_ATTEMPTS} 次）："
                      f"{picpath}：{result}")
                failed.append((index, picpath))
            else:
                saved += result
        pending = failed
        attempt += 1
    for index, picpath in pending:
        print(f"[{index}/{total}] 多次重试仍失败，跳过：{picpath}")
    return saved


async def recognize_images(path: str | None = None) -> list[str] | None:
    """识别 path 下的图片，按图片文件夹分别写入各自的 json，返回写入的 json 路径列表。

    path 可以是单个图片文件夹，也可以是包含多个图片文件夹的父目录；每个图片
    文件夹对应 data/json/<文件夹名>.json，新词条只追加到自己的 json，不会覆盖
    其它来源的 json。每张图片识别完就立即写入，不必等全部识别结束。path 为空时
    交互询问，直接回车则使用工作目录下的 images；路径必须位于工作目录内。
    没有识别到任何词条时返回 None。
    """
    if not path:
        path = input("请输入图片路径（回车使用工作目录下的 images）：").strip().strip('"')
        if not path:
            path = images_dir()
            print(f"使用默认路径：{path}")
    try:
        path = ensure_in_workspace(path, "图片路径")
    except ValueError as exc:
        print(exc)
        return None
    if not os.path.exists(path):
        print("路径不存在，请检查后重试")
        return None
    try:
        image_dirs = find_image_dirs(path)
    except NotADirectoryError:
        print(f"路径不是目录：{path}")
        return None
    if not image_dirs:
        print(f"目录及其子目录里没有图片：{path}")
        return None

    jsonpaths = []
    for image_dir in image_dirs:
        jsonpath = image_dir_to_json_path(image_dir)
        print(f"\n识别图片文件夹：{image_dir} → {jsonpath}")
        saved = await recognize_dir(image_dir, jsonpath)
        if not saved:
            print(f"{image_dir} 没有识别出词条，未写入 {jsonpath}")
            continue
        print(f"共 {saved} 条词条已追加进：{jsonpath}")
        jsonpaths.append(jsonpath)
    if not jsonpaths:
        print("没有识别出任何词条，未写入任何 json")
        return None
    return jsonpaths


async def rank_words() -> list:
    """给 data/json 下所有词条 json 中未打分的词条打分并写回，返回全部词条。

    各 json 依次处理，单个 json 内部并发打分；只写回自己，不会跨文件覆盖。
    """
    jsonpaths = list_json_files()
    if not jsonpaths:
        print(f"{json_dir()} 下没有词条 json，请先识别图片")
        return []
    print(f"开始给 {len(jsonpaths)} 个词条 json 打分……")
    all_items = []
    for jsonpath in jsonpaths:
        print(f"\n读取词条库：{jsonpath}")
        all_items.extend(await rank_json(jsonpath))
    return all_items


def pick_by_score(items: list, pool_num: int, pick_num: int) -> list:
    """按分数分配概率，从分数最高的 pool_num 个词条中抽取 pick_num 个。

    分数越高被抽中的概率越大，抽样不放回；分数全为 0 时退化成等概率。
    :return: 抽中的词条，按分数从高到低排列
    """
    pool = sorted(items, key=lambda item: item.get(SCORE_KEY) or 0, reverse=True)[:pool_num]
    pick_num = min(pick_num, len(pool))
    weights = [item.get(SCORE_KEY) or 0 for item in pool]
    indexes = list(range(len(pool)))
    picked = []
    for _ in range(pick_num):
        current = [weights[i] for i in indexes]
        # 没有正分数时不能用全 0 权重，改为等概率抽取
        chosen = random.choices(indexes, weights=current if sum(current) > 0 else None, k=1)[0]
        indexes.remove(chosen)
        picked.append(pool[chosen])
    return sorted(picked, key=lambda item: item.get(SCORE_KEY) or 0, reverse=True)


def select_items(items: list, word_num: int, pool_num: int | None = None) -> list:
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
    词条来自 data/json 下的全部 json，还没有分数时会顺带补打分。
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
    mdpaths = []
    for index, result in enumerate(results, 1):
        if isinstance(result, BaseException):
            print(f"[{index}/{count}] 故事生成失败：{result}")
        else:
            mdpaths.append(result)
    return mdpaths


def _clear_scores_of_file(jsonpath: str) -> int:
    """把单个 json 里所有词条的分数置为 None，返回被清除的分数个数。"""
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


def clear_scores(jsonpath: str | None = None) -> int:
    """把 json 中所有词条的分数置为 None，供重新打分；返回被清除的分数个数。

    不传路径时清除 data/json 下的全部 json，避免漏清某个图片来源。
    """
    if jsonpath is None:
        jsonpaths = list_json_files()
        if not jsonpaths:
            print(f"{json_dir()} 下没有词条 json，没有需要清除的分数")
            return 0
        return sum(_clear_scores_of_file(path) for path in jsonpaths)
    return _clear_scores_of_file(jsonpath)


async def main():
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






