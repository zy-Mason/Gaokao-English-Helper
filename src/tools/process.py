# Copyright (C) 2026 Mason 朱懿
from .filex import (find_images, find_image_dirs, image_dir_to_json_path,
                    ensure_in_workspace, images_dir, json_dir, list_json_files)
from .dsocr import dsocr
from .word_jsoner import aijsoner
from .filex import get_file_object, md_to_pdf
from .rank import rank_json
from .draft_story import draft_story
import os
import json
import random
import asyncio

# 同时处理的图片数，避免一次性发出过多请求
IMAGE_CONCURRENCY = 50
# 同时生成的故事数上限，太高容易触发接口限流
STORY_CONCURRENCY = 10

async def process_images(picpath):
    """识别一张图片并返回新词条(一个列表，形如 [{"en":"grassy","zh":"长满草的", "score": None}])；不落盘，由调用方合并后统一写入。"""
    raw_word : str = await dsocr(picpath)
    json_word : str = await aijsoner(raw_word)
    # json_words 形如[{"en":"grassy","zh":"长满草的"},{"en":"grassland","zh":"草地"}]
    # 新词条先标记为未打分（score 为 None），交给 rank.rank_json 统一打分，保持词条 json 结构一致
    json_words = [{"en": item["en"], "zh": item["zh"], "score": None}
                  for item in json.loads(json_word)["items"]]

    print(f"    {picpath} 识别出 {len(json_words)} 条词条")
    return json_words

def save_words(json_words: list, jsonpath: str) -> str:
    """把新词条追加进指定 json 并返回文件路径；只追加不清空，重复识别不会丢旧词条。"""
    # 先以只读模式读出已有词条，with 保证异常时句柄也会关闭
    with get_file_object(jsonpath, "r") as datafile:
        former_text = datafile.read()
    # 首次运行时文件为空，视为还没有任何旧词条
    former_words = json.loads(former_text)["items"] if former_text.strip() else []
    # 再以写入模式覆盖整个文件，with 保证异常时句柄也会关闭
    with get_file_object(jsonpath, "w") as datafile:
        json.dump({"items": former_words + json_words}, datafile, ensure_ascii=False, indent=4)
    return jsonpath

async def recognize_dir(image_dir: str) -> list:
    """识别单个图片文件夹里的全部图片，返回新词条列表；不落盘。"""
    piclist = find_images(image_dir)
    total = len(piclist)
    semaphore = asyncio.Semaphore(IMAGE_CONCURRENCY)

    async def recognize(index, picpath):
        async with semaphore:
            print(f"[{index}/{total}] 正在识别图片：{picpath}")
            return await process_images(picpath)

    # 多张图片并发识别，全部识别完再一次性返回
    # all_words 是一个列表的列表，形如 [[{"en":"grassy","zh":"长满草的", "score": None}], [{"en":"grassland","zh":"草地", "score": None}]]
    all_words = await asyncio.gather(*(recognize(index, picpath)
                                      for index, picpath in enumerate(piclist, 1)))
    return [word for words in all_words for word in words]


async def recognize_images(path: str | None = None) -> list[str] | None:
    """识别 path 下的图片，按图片文件夹分别写入各自的 json，返回写入的 json 路径列表。

    path 可以是单个图片文件夹，也可以是包含多个图片文件夹的父目录；每个图片
    文件夹对应 data/json/<文件夹名>.json，新词条只追加到自己的 json，不会覆盖
    其它来源的 json。path 为空时交互询问，直接回车则使用工作目录下的 images；
    路径必须位于工作目录内。没有识别到任何词条时返回 None。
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
        json_words = await recognize_dir(image_dir)
        if not json_words:
            print(f"{image_dir} 没有识别出词条，未写入 {jsonpath}")
            continue
        print("图片识别完成，开始写入词条……")
        save_words(json_words, jsonpath)
        print(f"词条已追加进：{jsonpath}")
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
    pool = sorted(items, key=lambda item: item.get("score") or 0, reverse=True)[:pool_num]
    pick_num = min(pick_num, len(pool))
    weights = [item.get("score") or 0 for item in pool]
    indexes = list(range(len(pool)))
    picked = []
    for _ in range(pick_num):
        current = [weights[i] for i in indexes]
        # 没有正分数时不能用全 0 权重，改为等概率抽取
        chosen = random.choices(indexes, weights=current if sum(current) > 0 else None, k=1)[0]
        indexes.remove(chosen)
        picked.append(pool[chosen])
    return sorted(picked, key=lambda item: item.get("score") or 0, reverse=True)


def select_items(items: list, word_num: int, pool_num: int | None = None) -> list:
    """按取词方式选出要写进故事的词条。

    pool_num 为空时取分数最高的 word_num 个；指定时按分数分配概率抽取
    word_num 个。没有分数的按 0 处理。
    """
    if pool_num is None:
        return sorted(items, key=lambda item: item.get("score") or 0, reverse=True)[:word_num]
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
    with get_file_object(jsonpath, "r") as datafile:
        text = datafile.read()
    if not text.strip():
        print(f"{jsonpath} 为空，没有需要清除的分数")
        return 0
    items = json.loads(text)["items"]
    cleared = 0
    for item in items:
        if isinstance(item.get("score"), (int, float)):
            cleared += 1
        item["score"] = None
    with get_file_object(jsonpath, "w") as datafile:
        json.dump({"items": items}, datafile, ensure_ascii=False, indent=4)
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
    """完整流程：识别图片 → 打分 → 并发生成 n 个故事 → 转 PDF。"""
    if not await recognize_images():
        return
    await rank_words()
    word_num = int(input("请输入故事的词条数,必须是整数：").strip())
    count = int(input("请输入要并发生成的故事数量 n：").strip())
    mdpaths = await make_stories(word_num, count=count)
    if not mdpaths:
        return
    # md_to_pdf 是同步阻塞调用，放进线程并并发转换多个 PDF
    pdfpaths = await asyncio.gather(
        *(asyncio.to_thread(md_to_pdf, path) for path in mdpaths))
    for pdfpath in pdfpaths:
        print(f"PDF 已生成：{pdfpath}")






