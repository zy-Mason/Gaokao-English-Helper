# Copyright (C) 2026 Mason 朱懿
"""工作目录状态与目录布局：整个进程共用一个工作目录，images/data/output 都归到它下面，md 与 pdf 分置 output 子目录，故事数据落在 data/stories。"""
import logging
import os

__all__ = [
    "data_dir", "ensure_in_workspace", "images_dir", "is_in_workspace",
    "item_json_path", "json_dir", "log_dir", "md_dir", "output_dir", "pdf_dir",
    "prepare_workspace", "set_workspace", "story_json_dir", "story_json_path",
    "validate_workspace", "workspace_dir",
]

# 工作目录：main 启动时交互设置，images/data/output 都归到它下面
_WORKSPACE = ""
_LOGGER = logging.getLogger(__name__)


def validate_workspace(path: str) -> str:
    """校验工作目录存在且 images（若已存在）是文件夹，返回其绝对路径；不修改全局状态。

    images、data、output 都不要求预先存在：images 缺失时由入口询问图片来源目录并复制，
    data 与 output 由 prepare_workspace 创建；若已有同名文件占着 images 的位置，
    直接报错让用户先处理，避免后续创建目录时才抛 FileExistsError。
    """
    abs_path = os.path.abspath(path)
    if not os.path.isdir(abs_path):
        raise NotADirectoryError(f"目录不存在：{abs_path}")
    images = os.path.join(abs_path, "images")
    if os.path.lexists(images) and not os.path.isdir(images):
        raise NotADirectoryError(f"工作目录下的 images 不是文件夹：{images}，请改名或删除后再试")
    return abs_path


def set_workspace(path: str) -> str:
    """校验并设置工作目录，返回其绝对路径；校验失败抛异常由调用方提示重输。"""
    global _WORKSPACE
    abs_path = validate_workspace(path)
    _WORKSPACE = abs_path
    return abs_path


def workspace_dir() -> str:
    """当前工作目录；未设置时返回空串，路径按相对当前目录处理。"""
    return _WORKSPACE


def images_dir() -> str:
    """工作目录下的图片根目录。"""
    return os.path.join(workspace_dir(), "images")


def data_dir() -> str:
    """工作目录下的 data 目录，存放词条库、故事数据与运行日志。"""
    return os.path.join(workspace_dir(), "data")


def json_dir() -> str:
    """词条库目录：data/json，每张图片对应一个同名词条文件。"""
    return os.path.join(data_dir(), "json")


def story_json_dir() -> str:
    """故事数据目录：data/stories，每篇故事对应一个同主名 json。"""
    return os.path.join(data_dir(), "stories")


def log_dir(root: str | None = None) -> str:
    """日志目录：data/logs；root 为空时取当前工作目录，供挂盘前/切换目录时指定。"""
    base = workspace_dir() if root is None else root
    return os.path.join(base, "data", "logs")


def item_json_path(image_path: str, out_dir: str | None = None) -> str:
    """图片对应的词条文件路径：data/json/<图片同名>.json，对应关系只由文件名决定。

    必须在 set_workspace 之后调用：路径随工作目录变化，不能存成模块级常量。
    :param image_path: 图片路径，如 images/unit1.jpg
    :param out_dir: 词条文件所在目录，为空时取当前工作目录的 data/json；
        批量识别时可显式传入，便于测试或指定输出位置
    """
    directory = json_dir() if out_dir is None else out_dir
    stem = os.path.splitext(os.path.basename(image_path))[0]
    return os.path.join(directory, f"{stem}.json")


def output_dir() -> str:
    """工作目录下的 output 根目录，其下再分 md 与 pdf 子目录。"""
    return os.path.join(workspace_dir(), "output")


def md_dir() -> str:
    """output 下的 md 目录，所有生成的 Markdown 都放在这里。"""
    return os.path.join(output_dir(), "md")


def pdf_dir() -> str:
    """output 下的 pdf 目录，所有转换出的 PDF 都放在这里。"""
    return os.path.join(output_dir(), "pdf")


def story_json_path(md_path: str, out_dir: str | None = None) -> str:
    """故事 md 对应的数据 json 路径：data/stories/<md 同主名>.json。

    与词条库目录分开，避免故事词汇清单被当成词条汇总进打分与选词。
    :param md_path: 故事 md 路径，如 output/md/story_20261224_143700.md
    :param out_dir: 故事数据目录，为空时取当前工作目录的 data/stories
    """
    directory = story_json_dir() if out_dir is None else out_dir
    stem = os.path.splitext(os.path.basename(md_path))[0]
    return os.path.join(directory, f"{stem}.json")


def prepare_workspace(path: str) -> str:
    """设置工作目录并创建 images、data、data/json、data/stories、data/logs、output/md、output/pdf 子目录，返回绝对路径。

    这些子目录都不要求预先存在，启动时统一创建，避免写文件时缺目录；
    images 缺失时的图片来源复制在入口里完成（本层不负责交互与复制）。
    命令行与 Web 入口共用这一处。
    """
    workspace = set_workspace(path)
    os.makedirs(images_dir(), exist_ok=True)
    os.makedirs(json_dir(), exist_ok=True)
    os.makedirs(story_json_dir(), exist_ok=True)
    os.makedirs(log_dir(), exist_ok=True)
    os.makedirs(md_dir(), exist_ok=True)
    os.makedirs(pdf_dir(), exist_ok=True)
    _LOGGER.info("工作目录已准备：%s（images/data/json/data/stories/data/logs/output/md/output/pdf）",
                 workspace)
    return workspace


def is_in_workspace(path: str) -> bool:
    """判断路径是否位于工作目录内；未设置工作目录时不限制，视为在范围内。"""
    root = workspace_dir()
    if not root:
        return True
    # Windows 路径大小写不敏感，统一 normcase 后比较前缀
    root_n = os.path.join(os.path.normcase(os.path.abspath(root)), "")
    path_n = os.path.normcase(os.path.abspath(path))
    return path_n == root_n.rstrip(os.sep) or path_n.startswith(root_n)


def ensure_in_workspace(path: str, what: str = "路径") -> str:
    """校验路径位于工作目录内并返回其绝对路径；越界抛 ValueError。

    :param path: 待校验路径，可以是相对路径
    :param what: 出错提示里的路径类型，如“md 路径”“图片路径”
    """
    abs_path = os.path.abspath(path)
    if not is_in_workspace(abs_path):
        raise ValueError(f"{what}必须位于工作目录内：{abs_path}（工作目录：{workspace_dir()}）")
    return abs_path
