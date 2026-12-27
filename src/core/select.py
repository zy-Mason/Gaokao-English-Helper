# Copyright (C) 2026 Mason 朱懿
"""按分数抽取词条：只处理内存中的列表，无 IO、无网络。"""
import random

from .schema import SCORE_KEY, WordItem

__all__ = ["pick_by_score", "select_items"]


def pick_by_score(items: list[WordItem], pool_num: int, pick_num: int) -> list[WordItem]:
    """按分数分配概率，从分数最高的 pool_num 个词条中抽取 pick_num 个。

        分数越高被抽中的概率越大，抽样不放回；分数全为 0 时退化成等概率。

        Args:
            items: 候选词条列表，缺少分数时按 0 处理。
            pool_num: 候选池大小，取分数最高的前 pool_num 个词条。
            pick_num: 要抽取的词条数量，超过候选池大小时取满候选池。

        Returns:
            抽中的词条列表，按分数从高到低排列。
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

        Args:
            items: 候选词条列表，缺少分数时按 0 处理。
            word_num: 最终选出的词条数量。
            pool_num: 概率抽样的候选池大小；为 None 时直接取分数最高的 word_num 个。

        Returns:
            选出的词条列表；指定 pool_num 时按分数概率不放回抽取，否则按分数降序截取。
    """
    if pool_num is None:
        return sorted(items, key=lambda item: item.get(SCORE_KEY) or 0, reverse=True)[:word_num]
    return pick_by_score(items, pool_num, word_num)
