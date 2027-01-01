# Copyright (C) 2026 Mason 朱懿
"""工作目录状态与目录布局：整个进程共用一个工作目录，素材放 data/source，data/output 都归到它下面，md 与 pdf 分置 output 子目录，故事数据落在 data/stories。"""
import logging
import os

from .compat import legacy_images_dir, migrate_legacy_images

__all__ = [
    "assign_item_paths", "data_dir", "ensure_in_workspace",
    "item_json_path", "json_dir", "log_dir", "md_dir", "output_dir", "pdf_dir",
    "prepare_workspace", "set_workspace", "source_dir", "story_json_dir",
    "story_json_path", "validate_workspace", "workspace_dir",
]

# 工作目录：main 启动时交互设置，data/output 都归到它下面
_WORKSPACE = ""
_LOGGER = logging.getLogger(__name__)


def validate_workspace(path: str) -> str:
    """校验工作目录存在且已有素材目录（若已存在）是文件夹，返回其绝对路径；不修改全局状态。

        data/source、data、output 都不要求预先存在：缺失时由入口询问素材来源目录并复制，
        其余目录由 prepare_workspace 创建；若已有同名文件占着 data/source 或旧版 images
        的位置，直接报错让用户先处理，避免后续创建目录时才抛 FileExistsError。

        Args:
            path: 待校验的工作目录路径。

        Returns:
            工作目录绝对路径；不存在或素材目录同名项非文件夹时抛 NotADirectoryError。
    """
    abs_path = os.path.abspath(path)
    if not os.path.isdir(abs_path):
        raise NotADirectoryError(f"目录不存在：{abs_path}")
    source = os.path.join(abs_path, "data", "source")
    if os.path.lexists(source) and not os.path.isdir(source):
        raise NotADirectoryError(
            f"工作目录下的 data/source 不是文件夹：{source}，请改名或删除后再试")
    # COMPAT-2.0(legacy-images-migration): 旧版 images 位于工作目录根下，2.0 移除
    legacy = legacy_images_dir(abs_path)
    if os.path.lexists(legacy) and not os.path.isdir(legacy):
        raise NotADirectoryError(
            f"工作目录下的 images 不是文件夹：{legacy}，请改名或删除后再试")
    return abs_path


def set_workspace(path: str) -> str:
    """校验并设置工作目录，返回其绝对路径；校验失败抛异常由调用方提示重输。

        Args:
            path: 待设置的工作目录路径。

        Returns:
            设置后的工作目录绝对路径；校验失败时抛异常。
    """
    global _WORKSPACE
    abs_path = validate_workspace(path)
    _WORKSPACE = abs_path
    return abs_path


def workspace_dir() -> str:
    """当前工作目录；未设置时返回空串，路径按相对当前目录处理。

        Returns:
            当前工作目录绝对路径；尚未设置时返回空字符串。
    """
    return _WORKSPACE


def source_dir(root: str | None = None) -> str:
    """工作目录下的素材目录：data/source，图片与 txt/md 混放。

        Args:
            root: 显式指定的工作目录路径；为 None 时取当前工作目录。

        Returns:
            指定工作目录下的 data/source 目录路径。
    """
    base = workspace_dir() if root is None else root
    return os.path.join(base, "data", "source")


def data_dir() -> str:
    """工作目录下的 data 目录，存放词条库、故事数据与运行日志。

        Returns:
            工作目录下的 data 目录路径。
    """
    return os.path.join(workspace_dir(), "data")


def json_dir() -> str:
    """词条库目录：data/json，每份素材对应一个同名词条文件。

        Returns:
            工作目录下的 data/json 目录路径。
    """
    return os.path.join(data_dir(), "json")


def story_json_dir() -> str:
    """故事数据目录：data/stories，每篇故事对应一个同主名 json。

        Returns:
            工作目录下的 data/stories 目录路径。
    """
    return os.path.join(data_dir(), "stories")


def log_dir(root: str | None = None) -> str:
    """日志目录：data/logs；root 为空时取当前工作目录，供挂盘前/切换目录时指定。

        Args:
            root: 显式指定的工作目录路径；为 None 时取当前工作目录。

        Returns:
            指定工作目录下的 data/logs 目录路径。
    """
    base = workspace_dir() if root is None else root
    return os.path.join(base, "data", "logs")


def item_json_path(source_path: str, out_dir: str | None = None) -> str:
    """素材对应的词条文件路径：data/json/<素材主名>.json，对应关系只由文件名决定。

        必须在 set_workspace 之后调用：路径随工作目录变化，不能存成模块级常量。

        Args:
            source_path: 素材路径，如 data/source/unit1.jpg 或 data/source/unit1.txt。
            out_dir: 词条文件所在目录，为空时取当前工作目录的 data/json。

        Returns:
            与素材同主名的词条 json 路径。
    """
    directory = json_dir() if out_dir is None else out_dir
    stem = os.path.splitext(os.path.basename(source_path))[0]
    return os.path.join(directory, f"{stem}.json")


def assign_item_paths(sources: list[str], out_dir: str) -> dict[str, str]:
    """为一批素材分配互不冲突的词条 json 路径，返回 {素材路径: json 路径}。

        素材同主名时（如 a.jpg 与 a.png，或 a.jpg 与 a.txt）按给定顺序追加 _2、_3，
        保证同一批素材各自对应一个独立文件；不检查磁盘上是否已存在。

        Args:
            sources: 已排序的素材路径列表。
            out_dir: 词条 json 输出目录。

        Returns:
            以素材路径为键、互不冲突的词条 json 路径为值的映射。
    """
    targets: dict[str, str] = {}
    taken: set[str] = set()
    for source in sources:
        path = item_json_path(source, out_dir)
        base, ext = os.path.splitext(path)
        index = 2
        while path in taken:
            path = f"{base}_{index}{ext}"
            index += 1
        taken.add(path)
        targets[source] = path
    return targets


def output_dir() -> str:
    """工作目录下的 output 根目录，其下再分 md 与 pdf 子目录。

        Returns:
            工作目录下的 output 目录路径。
    """
    return os.path.join(workspace_dir(), "output")


def md_dir() -> str:
    """output 下的 md 目录，所有生成的 Markdown 都放在这里。

        Returns:
            工作目录下的 output/md 目录路径。
    """
    return os.path.join(output_dir(), "md")


def pdf_dir() -> str:
    """output 下的 pdf 目录，所有转换出的 PDF 都放在这里。

        Returns:
            工作目录下的 output/pdf 目录路径。
    """
    return os.path.join(output_dir(), "pdf")


def story_json_path(md_path: str, out_dir: str | None = None) -> str:
    """故事 md 对应的数据 json 路径：data/stories/<md 同主名>.json。

        与词条库目录分开，避免故事词汇清单被当成词条汇总进打分与选词。

        Args:
            md_path: 故事 md 路径，如 output/md/story_20261224_143700.md。
            out_dir: 故事数据目录，为空时取当前工作目录的 data/stories。

        Returns:
            与故事 md 同主名的数据 json 路径。
    """
    directory = story_json_dir() if out_dir is None else out_dir
    stem = os.path.splitext(os.path.basename(md_path))[0]
    return os.path.join(directory, f"{stem}.json")


def prepare_workspace(path: str) -> str:
    """设置工作目录，创建 data/source 等全部子目录并把旧版 images 搬迁合并进 data/source。

        这些子目录都不要求预先存在，启动时统一创建，避免写文件时缺目录；
        data/source 缺失时的素材复制在入口里完成（本层不负责交互与复制）。

        Args:
            path: 待设置的工作目录路径。

        Returns:
            准备完成的工作目录绝对路径，同时创建上述各子目录。
    """
    workspace = set_workspace(path)
    # COMPAT-2.0(legacy-images-migration): 旧版 images 自动搬迁合并进 data/source，2.0 移除
    migrate_legacy_images(workspace)
    os.makedirs(source_dir(), exist_ok=True)
    os.makedirs(json_dir(), exist_ok=True)
    os.makedirs(story_json_dir(), exist_ok=True)
    os.makedirs(log_dir(), exist_ok=True)
    os.makedirs(md_dir(), exist_ok=True)
    os.makedirs(pdf_dir(), exist_ok=True)
    _LOGGER.info("工作目录已准备：%s（data/source/data/json/data/stories/data/logs/output/md/output/pdf）",
                 workspace)
    return workspace


def _is_within(path: str, root: str) -> bool:
    """按绝对路径字面判断路径是否位于根目录内（含根目录自身），不解析符号链接。

        Args:
            path: 待判断的路径，可以是相对路径。
            root: 作为边界的根目录路径。

        Returns:
            路径在根目录内时返回 True；根目录为空、越界或跨盘符时返回 False。
    """
    if not root or not root.strip():
        return False
    root_abs = os.path.abspath(root)
    path_abs = os.path.abspath(path)
    # Windows 路径大小写不敏感，统一 normcase 后再比较
    norm_root = os.path.normcase(root_abs)
    norm_path = os.path.normcase(path_abs)
    if norm_path == norm_root:
        return True
    try:
        return os.path.commonpath([norm_path, norm_root]) == norm_root
    except ValueError:
        return False


def ensure_in_workspace(path: str, what: str = "路径") -> str:
    """校验路径位于工作目录内并返回其绝对路径；越界或未设置工作目录时抛 ValueError。

        只做字面路径比较，不解析符号链接；未设置工作目录时直接报错，不放行任何路径。

        Args:
            path: 待校验路径，可以是相对路径。
            what: 出错提示里的路径类型，如“md 路径”“图片路径”。

        Returns:
            位于工作目录内的绝对路径；未设置工作目录或越界时抛 ValueError。
    """
    abs_path = os.path.abspath(path)
    root = workspace_dir()
    if not root:
        raise ValueError(f"尚未设置工作目录，无法校验{what}：{abs_path}")
    if not _is_within(abs_path, root):
        raise ValueError(f"{what}必须位于工作目录内：{abs_path}（工作目录：{root}）")
    return abs_path
