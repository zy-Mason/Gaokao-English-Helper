# Copyright (C) 2026 Mason 朱懿
"""文件查找：最近修改的 md，排除默写版产物。"""
import os
from pathlib import Path

from src.infra import io


def test_find_latest_md_picks_newest_and_skips_dictation(workspace):
    old = Path(workspace) / "old.md"
    new = Path(workspace) / "new.md"
    dictation = Path(workspace) / "x_dictation.md"
    for path, mtime in ((old, 1), (new, 2), (dictation, 3)):
        path.write_text("", encoding="utf-8")
        os.utime(path, (mtime, mtime))
    assert os.path.basename(io.find_latest_md()) == "new.md"
