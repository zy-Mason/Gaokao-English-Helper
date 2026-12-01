# Copyright (C) 2026 Mason 朱懿
import asyncio
import os

from infra.cli import ask_positive_int, ask_story_count, ask_word_num, normalize_digits
from infra.io import find_latest_md
from infra.paths import data_dir, ensure_in_workspace, output_dir, set_workspace, workspace_dir
from infra.pdf import md_to_pdf
from tools.process import (
    clear_scores,
    main as process_main,
    make_stories,
    rank_words,
    recognize_images,
)
from tools.to_dictation import dictation, dictation_zh

MENU: str = """请选择要执行的流程：
  1. 识别 images 目录为 JSON（写入 data/json/words.json）
  2. 给词条打分（words.json 中未打分的词条）
  3. 写故事并转 PDF（可并发生成 n 个）
  4. 清除 words.json 中的分数（重新打分前使用）
  5. 走完整流程（识别 → 打分 → n 个故事 → PDF）
  6. 生成默写版 md（加横线）并转 PDF
  7. 把指定 md 转成同目录 PDF
  8. 生成中文默写版（译文+横线）并转 PDF
  9. 按分数概率写故事并转 PDF（前 x 个中抽 y 个，可并发生成 n 个）
  0. 退出"""

# 菜单可选编号，必须与 MENU 保持一致；输入会先归一化，全角的 ９ 也算 9
CHOICES: set[str] = {"1", "2", "3", "4", "5", "6", "7", "8", "9"}


def read_choice() -> str:
    """读取菜单选项编号：归一化全角数字并去掉首尾空白，避免全角 ９ 被当成无效选项。"""
    return normalize_digits(input("请输入选项编号："))


def ask_md_path() -> str | None:
    """交互读取要生成默写版的 md 路径；回车则取工作目录下最近修改的 md。"""
    default = find_latest_md()
    if default:
        prompt = f"请输入要转换的 md 路径，回车默认为 {default}："
    else:
        prompt = "请输入要转换的 md 路径："
    path = input(prompt).strip().strip('"')
    if path:
        try:
            return ensure_in_workspace(path, "md 路径")
        except ValueError as exc:
            print(exc)
            return None
    if not default:
        print(f"{workspace_dir()} 下没有可用的 md，请先生成故事")
        return None
    print(f"使用默认 md：{default}")
    return default


async def story_to_pdf(word_num: int, pool_num: int | None = None,
                       count: int = 1) -> None:
    """并发生成 count 个故事并转 PDF；一篇都没生成时直接返回。

    :param word_num: 每篇要用的词条数
    :param pool_num: 指定时按分数分配概率，从分数最高的 pool_num 个词条中抽取
    :param count: 要并发生成的故事数量
    """
    mdpaths = await make_stories(word_num, pool_num, count)
    if not mdpaths:
        return
    # md_to_pdf 是同步阻塞调用，放进线程并并发转换多个 PDF
    pdfpaths = await asyncio.gather(
        *(asyncio.to_thread(md_to_pdf, path) for path in mdpaths))
    for pdfpath in pdfpaths:
        print(f"PDF 已生成：{pdfpath}")


async def run_choice(choice: str) -> None:
    """执行用户选择的单个流程。"""
    if choice == "1":
        await recognize_images()
    elif choice == "2":
        await rank_words()
    elif choice == "3":
        await story_to_pdf(ask_word_num(), count=ask_story_count())
    elif choice == "4":
        clear_scores()
    elif choice == "5":
        await process_main()
    elif choice == "6":
        mdpath = ask_md_path()
        if mdpath:
            new_mdpath = dictation(mdpath)
            # md_to_pdf 是同步阻塞调用，放进线程避免卡住事件循环
            pdfpath = await asyncio.to_thread(md_to_pdf, new_mdpath)
            print(f"PDF 已生成：{pdfpath}")
    elif choice == "7":
        mdpath = input("请输入要转 PDF 的 md 路径：").strip().strip('"')
        if not mdpath:
            print("未输入路径，已取消")
            return
        try:
            mdpath = ensure_in_workspace(mdpath, "md 路径")
        except ValueError as exc:
            print(exc)
            return
        # PDF 与 md 同目录，文件名相同；md_to_pdf 是同步阻塞调用，放进线程
        pdfpath = await asyncio.to_thread(md_to_pdf, mdpath)
        print(f"PDF 已生成：{pdfpath}")
    elif choice == "8":
        mdpath = ask_md_path()
        if mdpath:
            # 翻译和转 PDF 都在 dictation_zh 里完成，成功后会打印两个路径
            await dictation_zh(mdpath)
    elif choice == "9":
        pool_num = ask_positive_int("请输入候选词条数量 x（从分数最高的前 x 个里抽）：")
        word_num = ask_positive_int("请输入要抽取的单词数量 y：")
        await story_to_pdf(word_num, pool_num, count=ask_story_count())


def ask_workspace() -> str:
    """交互读取工作目录：要求目录存在且含 images 文件夹，data、output 运行时自动创建。"""
    while True:
        # 去掉首尾空白，兼容从资源管理器复制的带引号路径
        path = input("请输入工作目录（需包含 images 文件夹）：").strip().strip('"')
        if not path:
            print("工作目录不能为空，请重新输入")
            continue
        try:
            workspace = set_workspace(path)
        except (NotADirectoryError, FileNotFoundError) as exc:
            print(exc)
            continue
        # data、output 不要求预先存在，启动时统一创建，避免写文件时缺目录
        os.makedirs(data_dir(), exist_ok=True)
        os.makedirs(output_dir(), exist_ok=True)
        print(f"工作目录：{workspace}")
        print(f"词条库目录：{data_dir()}")
        print(f"输出目录：{output_dir()}")
        return workspace


async def interact() -> None:
    """命令行交互：先确认工作目录，然后每执行完一个流程就回到菜单，直到用户选择退出。

    整个程序生命周期共用一个事件循环（由 __main__ 里唯一的 asyncio.run 创建），
    保证 AsyncOpenAI 客户端的连接池跨流程复用，不会反复重建。
    """
    # 工作目录决定 data/output 的位置，必须在执行任何流程前设定
    ask_workspace()
    while True:
        print(MENU)
        choice = read_choice()
        if choice == "0":
            print("已退出")
            return
        if choice not in CHOICES:
            print("无效的选项，请重新输入")
            continue
        try:
            await run_choice(choice)
        except Exception as exc:  # 单个流程失败不退出，回到菜单重新选择
            print(f"执行出错：{exc}")


if __name__ == "__main__":
    asyncio.run(interact())
