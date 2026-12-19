# Copyright (C) 2026 Mason 朱懿
"""默写版：加粗片段追加序号与横线。"""
from src.flows import dictation


def test_add_blanks_appends_index_and_underline():
    blanked = dictation.add_blanks("**Crowds jammed the entrance** to the door.")
    assert "1." in blanked and "__" in blanked
