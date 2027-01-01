# Copyright (C) 2026 Mason 朱懿
"""2.0 兼容层：旧版 <工作目录>/images 素材目录的探测与搬迁合并。

# COMPAT-2.0(legacy-images-migration): 见 docs/COMPAT-2.0.md，2.0 移除
"""
import filecmp
import logging
import os
import shutil
from dataclasses import dataclass, field

__all__ = [
    "MigrationReport", "legacy_images_dir", "migrate_legacy_images",
]

_LOGGER = logging.getLogger(__name__)
_LEGACY_DIR_NAME = "images"


@dataclass(frozen=True)
class MigrationReport:
    """旧版 images 目录的搬迁摘要。

    Attributes:
        moved: 成功迁移的旧文件数量。
        deduped: 与 data/source 中已有文件内容相同而去重的数量。
        renamed: 因同名不同内容被加 _legacy 后缀迁入的新文件名列表。
        errors: 搬迁过程中的失败说明列表。
        removed_legacy: 旧版 images 目录是否已清空并删除。
    """

    moved: int = 0
    deduped: int = 0
    renamed: tuple[str, ...] = ()
    errors: tuple[str, ...] = ()
    removed_legacy: bool = False


@dataclass
class _MigrationState:
    """内部累积状态：统计迁移、去重、改名与失败项。"""

    moved: int = 0
    deduped: int = 0
    renamed: list[str] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)


# COMPAT-2.0(legacy-images-migration): 旧版素材目录位于工作目录根下的 images
def legacy_images_dir(workspace: str) -> str:
    """返回旧版工作目录的 images 素材目录路径。

        Args:
            workspace: 工作目录绝对路径。

        Returns:
            旧版 `<工作目录>/images` 路径。
    """
    return os.path.join(workspace, _LEGACY_DIR_NAME)


def _free_legacy_path(target: str) -> str:
    """为同名冲突的旧文件生成不冲突的 _legacy 后缀路径。

        Args:
            target: 新目录中已被占用的目标路径。

        Returns:
            加 _legacy（必要时继续编号）且尚未被占用的路径。
    """
    base, ext = os.path.splitext(target)
    candidate = f"{base}_legacy{ext}"
    index = 2
    while os.path.lexists(candidate):
        candidate = f"{base}_legacy_{index}{ext}"
        index += 1
    return candidate


def _same_content(first: str, second: str) -> bool:
    """判断两个文件内容是否逐字节相同。

        Args:
            first: 第一个文件路径。
            second: 第二个文件路径。

        Returns:
            两个文件大小与内容均相同时返回 True，否则返回 False。
    """
    try:
        if os.path.getsize(first) != os.path.getsize(second):
            return False
        return filecmp.cmp(first, second, shallow=False)
    except OSError:
        return False


def _move_file(source: str, target: str, state: _MigrationState) -> None:
    """把旧文件移动到新位置，失败时记录错误并保留原文件。

        Args:
            source: 旧文件路径。
            target: 目标文件路径。
            state: 本次迁移的累积状态。

        Returns:
            无返回值；成功时更新迁移计数，失败时追加错误说明。
    """
    try:
        os.replace(source, target)
        state.moved += 1
    except OSError as exc:
        state.errors.append(f"{source} → {target}：{exc}")
        _LOGGER.error("迁移旧素材失败：%s → %s：%s", source, target, exc)


def _move_dir(source: str, target: str, state: _MigrationState) -> None:
    """把发生类型冲突的旧目录改名搬到新位置。

        Args:
            source: 旧目录路径。
            target: 改名后的目标路径。
            state: 本次迁移的累积状态。

        Returns:
            无返回值；成功时记录改名项，失败时追加错误说明。
    """
    try:
        shutil.move(source, target)
        state.renamed.append(target)
    except OSError as exc:
        state.errors.append(f"{source} → {target}：{exc}")
        _LOGGER.error("迁移旧素材目录失败：%s → %s：%s", source, target, exc)


def _merge_legacy_tree(legacy_dir: str, dest_dir: str,
                       state: _MigrationState) -> None:
    """递归合并旧目录内容进新目录。

        同名文件内容相同则去重删除旧文件；内容不同则给旧文件加 _legacy 后缀搬入；
        旧子目录与新目录合并，文件与目录同名冲突时给旧项加 _legacy 后缀搬入。

        Args:
            legacy_dir: 待搬迁的旧目录路径。
            dest_dir: 目标新目录路径。
            state: 本次迁移的累积状态。

        Returns:
            无返回值；直接移动/删除旧目录中的条目并更新累积状态。
    """
    try:
        entries = sorted(os.scandir(legacy_dir), key=lambda entry: entry.name)
    except OSError as exc:
        state.errors.append(f"读取旧目录失败：{legacy_dir}：{exc}")
        _LOGGER.error("读取旧素材目录失败：%s：%s", legacy_dir, exc)
        return
    for entry in entries:
        source = entry.path
        target = os.path.join(dest_dir, entry.name)
        if entry.is_dir(follow_symlinks=False):
            if not os.path.lexists(target):
                try:
                    os.makedirs(target, exist_ok=True)
                except OSError as exc:
                    state.errors.append(f"创建目录失败：{target}：{exc}")
                    continue
                _merge_legacy_tree(source, target, state)
                _remove_empty_dir(source, state)
                # 新建的空目标子目录不留：迁移后为空则删掉，避免 data/source 出现空目录
                try:
                    os.rmdir(target)
                except OSError:
                    pass
            elif os.path.isdir(target):
                _merge_legacy_tree(source, target, state)
                _remove_empty_dir(source, state)
            else:
                alt = _free_legacy_path(target)
                _move_dir(source, alt, state)
            continue
        if not os.path.lexists(target):
            _move_file(source, target, state)
        elif os.path.isfile(target) and _same_content(source, target):
            try:
                os.remove(source)
                state.deduped += 1
            except OSError as exc:
                state.errors.append(f"删除重复文件失败：{source}：{exc}")
        else:
            alt = _free_legacy_path(target)
            before = state.moved
            _move_file(source, alt, state)
            if state.moved > before:
                state.renamed.append(alt)


def _remove_empty_dir(path: str, state: _MigrationState) -> None:
    """尝试删除已经清空的旧子目录，非空时保留并记录错误。

        Args:
            path: 旧子目录路径。
            state: 本次迁移的累积状态。

        Returns:
            无返回值；目录为空时删除，非空或删除失败时追加错误说明。
    """
    try:
        os.rmdir(path)
    except OSError as exc:
        state.errors.append(f"旧目录未能清空：{path}：{exc}")
        _LOGGER.warning("旧素材子目录未清空：%s：%s", path, exc)


# COMPAT-2.0(legacy-images-migration): 旧版 images 整体搬迁合并，2.0 移除
def migrate_legacy_images(workspace: str) -> MigrationReport:
    """把工作目录根下的旧版 images 递归合并进 data/source。

        仅在旧目录存在时生效；同内容文件去重，同名不同内容给旧文件加 _legacy 后缀，
        失败项留在旧位置；旧目录清空后删除，否则保留。

        Args:
            workspace: 工作目录绝对路径。

        Returns:
            包含迁移、去重、改名、失败与删除状态的迁移摘要。
    """
    legacy = legacy_images_dir(workspace)
    if not os.path.isdir(legacy):
        return MigrationReport()
    dest = os.path.join(workspace, "data", "source")
    try:
        os.makedirs(dest, exist_ok=True)
    except OSError as exc:
        error = f"创建素材目录失败：{dest}：{exc}"
        _LOGGER.error("%s", error)
        return MigrationReport(errors=(error,))
    state = _MigrationState()
    _merge_legacy_tree(legacy, dest, state)
    removed = False
    try:
        os.rmdir(legacy)
        removed = True
    except OSError as exc:
        # 目录非空（通常是失败项留存）或删除受限：保留旧目录；已有失败项时不重复记错
        if not state.errors:
            state.errors.append(f"旧版 images 目录未删除：{legacy}：{exc}")
        _LOGGER.warning("旧版 images 目录未删除：%s：%s", legacy, exc)
    report = MigrationReport(
        moved=state.moved,
        deduped=state.deduped,
        renamed=tuple(state.renamed),
        errors=tuple(state.errors),
        removed_legacy=removed,
    )
    if report.moved or report.deduped or report.renamed or report.errors:
        from .log import ui_log

        ui_log(
            "已搬迁旧版 images 素材到 data/source：迁移 %d 个，去重 %d 个，冲突改名 %d 个",
            report.moved, report.deduped, len(report.renamed))
        for name in report.renamed:
            ui_log("旧素材同名冲突，已改名迁入：%s", name, level=logging.WARNING)
        for error in report.errors:
            ui_log("旧素材搬迁失败项：%s", error, level=logging.ERROR)
    return report
