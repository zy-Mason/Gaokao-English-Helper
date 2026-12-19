# Copyright (C) 2026 Mason 朱懿
"""默写版：加粗片段追加序号与横线，以及落盘生成 _dictation.md。"""
import os
from pathlib import Path

import pytest

from src.flows import dictation


def test_add_blanks_appends_index_and_underline():
    blanked = dictation.add_blanks("**Crowds jammed the entrance** to the door.")
    assert "1." in blanked and "__" in blanked


def test_dictation_writes_new_md_with_blanks(tmp_path):
    source = tmp_path / "story.md"
    source.write_text("Before **look forward to** after.", encoding="utf-8")
    result = dictation.dictation(str(source))
    assert os.path.basename(result) == "story_dictation.md"
    content = Path(result).read_text(encoding="utf-8")
    assert "1." in content and "__" in content
    # 原故事文件保持不变，默写版另存为新文件
    assert source.read_text(encoding="utf-8") == "Before **look forward to** after."


def test_dictation_raises_when_source_missing(tmp_path):
    with pytest.raises(FileNotFoundError):
        dictation.dictation(str(tmp_path / "missing.md"))
