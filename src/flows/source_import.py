# Copyright (C) 2026 Mason 朱懿
"""统一素材导入编排：扫描 data/source 的图片与 txt/md，按后缀分派并写入同名词条 json。

图片走 flows.ocr 的视觉识别链，txt/md 走 flows.text_import 的文本整理链；
两者的目标 json 路径统一由 infra.paths.assign_item_paths 分配，共用跳过已存在、
单文件失败隔离与结果汇总规则。
"""
import asyncio
import logging
import os
import time

from ..core.store import load_library, save_items
from ..infra.io import IMAGE_EXTS, find_sources
from ..infra.log import task_context, timing_extra, ui_log
from ..infra.paths import assign_item_paths, json_dir, source_dir

from .ocr import IMAGE_CONCURRENCY, process_images
from .text_import import TEXT_CONCURRENCY, process_text_file

__all__ = ["import_sources"]

_LOGGER = logging.getLogger(__name__)


async def import_sources() -> str | None:
    """识别 data/source 下的全部素材（图片与 txt/md），每份素材写入 data/json 下同名 json。

        已存在同名 json 的素材直接跳过；单个素材失败只记录并跳过，不影响其它素材。
        图片使用 IMAGE_CONCURRENCY 并发，文本使用 TEXT_CONCURRENCY 并发。

        Returns:
            词条库目录 data/json；data/source 不存在或识别后词条库为空时返回 None。
    """
    src_dir = source_dir()
    out_dir = json_dir()
    ui_log("识别素材目录：%s → %s（图片 OCR / txt、md 文本整理，每份素材一个同名 json）",
           src_dir, out_dir)
    started = time.perf_counter()
    try:
        files = find_sources(src_dir)
    except NotADirectoryError:
        ui_log("data/source 目录不存在：%s", src_dir, level=logging.WARNING)
        return None
    total = len(files)
    targets = assign_item_paths(files, out_dir)
    image_semaphore = asyncio.Semaphore(IMAGE_CONCURRENCY)
    text_semaphore = asyncio.Semaphore(TEXT_CONCURRENCY)

    async def import_one(index: int, path: str) -> int:
        """处理单个素材并落盘其词条 json。

            Args:
                index: 素材在本次批次中的序号（从 1 开始）。
                path: 素材文件路径。

            Returns:
                本次为该素材新写入的词条数；已存在同名 json 或无词条时返回 0。
        """
        jsonpath = targets[path]
        with task_context(f"识别 {index}/{total}"):
            # 一份素材一个 json：已经处理过就直接跳过，既不覆盖也不重复付费
            if os.path.isfile(jsonpath):
                ui_log("[%d/%d] 已存在词条文件，跳过：%s → %s",
                       index, total, path, jsonpath)
                return 0
            suffix = os.path.splitext(path)[1].lower()
            is_image = suffix in IMAGE_EXTS
            kind = "图片" if is_image else "文本"
            ui_log("[%d/%d] 正在处理%s：%s", index, total, kind, path)
            if is_image:
                async with image_semaphore:
                    words = await process_images(path)
            else:
                async with text_semaphore:
                    words = await process_text_file(path)
            if not words:
                ui_log("[%d/%d] 未提取到词条，跳过：%s", index, total, path,
                       level=logging.WARNING)
                return 0
            # 处理完一份立即落盘到自己的 json；同步阻塞写入不会被其它协程打断，无需加锁
            save_items(words, jsonpath)
            ui_log("[%d/%d] 已写入 %d 条词条：%s",
                   index, total, len(words), jsonpath)
            return len(words)

    # 全部素材并发处理；单个素材失败跳过，不拖累其它素材
    results = await asyncio.gather(
        *(import_one(index, path) for index, path in enumerate(files, 1)),
        return_exceptions=True)
    saved = 0
    failed = 0
    for (index, path), result in zip(enumerate(files, 1), results):
        if isinstance(result, BaseException):
            with task_context(f"识别 {index}/{total}"):
                ui_log("[%d/%d] 素材识别失败，跳过：%s：%s",
                       index, total, path, result,
                       level=logging.ERROR, exc_info=result)
            failed += 1
        else:
            saved += result
    _LOGGER.info(
        "素材识别完成：目录=%s 共 %d 个，写入 %d 条词条，失败 %d 个，耗时 %.2f 秒",
        src_dir, total, saved, failed, time.perf_counter() - started,
        extra=timing_extra())
    total_items = sum(len(items) for _, items in load_library(out_dir))
    if not total_items:
        ui_log("没有识别出任何词条（data/source 为空或识别失败），未写入 json",
               level=logging.WARNING)
        return None
    if saved:
        ui_log("本次共 %d 条词条已写入：%s", saved, out_dir)
    else:
        ui_log("没有新增词条（素材都已处理过或未提取到内容），词条库仍有 %d 条：%s",
               total_items, out_dir)
    return out_dir
