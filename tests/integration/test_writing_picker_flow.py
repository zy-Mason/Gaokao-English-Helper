# Copyright (C) 2026 Mason 朱懿
"""写作表达整理落盘链路：按页打标签写回 json，再按标签生成一份两列对照 md/PDF。"""
import asyncio
import json
from pathlib import Path
from types import SimpleNamespace

import pytest

from src.core import schema, store
from src.flows import json_retry, writing_picker
from src.infra import paths, pdf

pytestmark = pytest.mark.integration


def _fake_model(monkeypatch, responder):
    async def fake(messages, *args, **kwargs):
        return SimpleNamespace(content=responder(messages))

    monkeypatch.setattr(json_retry, "ask_ai_notool", fake)


def test_writing_to_pdf_tags_each_page_once_and_builds_two_column_md(
        monkeypatch, workspace):
    first = paths.item_json_path("images/a.jpg")
    second = paths.item_json_path("images/b.jpg")
    store.save_items([
        {**schema.new_item("decidedly", "坚定地"), schema.SCORE_KEY: 9.0},
        {**schema.new_item("oil the wheels", "推动"), schema.SCORE_KEY: 8.0},
    ], first)
    store.save_items([
        {**schema.new_item("big", "大"), schema.SCORE_KEY: 2.0},
        {**schema.new_item("be overwhelmed", "被淹没"), schema.SCORE_KEY: 7.5},
    ], second)
    tags = {
        "decidedly": "practical",
        "oil the wheels": "both",
        "be overwhelmed": "continuation",
    }
    payloads: list[list[dict[str, str]]] = []

    def responder(messages):
        sent = json.loads(messages[1]["content"])
        payloads.append(sent)
        # 不输出 zh、不要求原样顺序，并允许丢弃不重要的 big；其余按 en 映射回本地词条
        chosen = [entry for entry in reversed(sent) if entry["en"] in tags]
        return json.dumps({"items": [
            {"en": entry["en"], "tag": tags[entry["en"]]} for entry in chosen
        ]}, ensure_ascii=False)

    _fake_model(monkeypatch, responder)
    pdf_calls: list[tuple[str, str]] = []

    def fake_pdf(md_path: str, extra_style_sheet: str = "") -> str:
        pdf_calls.append((md_path, extra_style_sheet))
        target = Path(paths.pdf_dir()) / (Path(md_path).stem + ".pdf")
        target.write_bytes(b"%PDF")
        return str(target)

    monkeypatch.setattr(writing_picker, "md_to_pdf", fake_pdf)

    result = asyncio.run(writing_picker.writing_to_pdf())

    assert result is not None
    md_path, pdf_path = result
    # 两页各请求一次，且输入只有 en/zh，不含分数与已有标签
    assert len(payloads) == 2
    assert all(set(entry) == {"en", "zh"} for page in payloads for entry in page)
    text = Path(md_path).read_text(encoding="utf-8")
    assert "## 应用文（2 条）" in text
    assert "## 读后续写（2 条）" in text
    assert "| 坚定地 | decidedly | 推动 | oil the wheels |" in text
    assert text.count("推动") == 2  # both 在两个章节中都出现，不单独成节
    assert "大" not in text  # unimportant 不展示
    assert len(pdf_calls) == 1
    assert pdf_calls[0][1] == pdf.WRITING_STYLE_SHEET
    assert Path(pdf_path).read_bytes() == b"%PDF"
    # 标签落盘，en/zh/score 保持原样
    assert [item[schema.TAG_KEY] for item in store.load_items(first)] == [
        "practical", "both"]
    assert [item[schema.TAG_KEY] for item in store.load_items(second)] == [
        "unimportant", "continuation"]  # 模型丢弃的 big 本地记为 unimportant
    assert [item[schema.SCORE_KEY] for item in store.load_items(first)] == [9.0, 8.0]

    # 再次运行不重复请求模型，只按已有标签重新生成 md/PDF
    rerun_calls: list[object] = []

    async def fail(*args, **kwargs):
        rerun_calls.append(args)
        raise AssertionError("已打标签的词条不应再请求模型")

    monkeypatch.setattr(json_retry, "ask_ai_notool", fail)
    second_result = asyncio.run(writing_picker.writing_to_pdf())
    assert second_result is not None
    assert rerun_calls == []
    assert Path(second_result[0]).read_text(encoding="utf-8") == text
