# Copyright (C) 2026 Mason 朱懿
"""真实模型样本链路：用 tests/fixtures 里的真实返回驱动解析、打分、写故事与默写。

样本来源与字段说明见 tests/fixtures/README.md；这里只替换 ask_ai_notool，
链路其余部分（JSON 容错、重发追问、并发打分、落盘、默写）全部走生产代码。
"""
import asyncio
import json
import re
from pathlib import Path
from types import SimpleNamespace

import pytest

from src.core.schema import ITEMS_KEY, has_score, loads_object
from src.core.store import load_items, save_items
from src.flows import dictation, json_retry, ocr, rank, story
from src.flows.json_retry import ask_json_with_retry
from src.infra import paths

pytestmark = pytest.mark.integration

FIXTURES = Path(__file__).resolve().parents[2] / "fixtures"
REPLIES = FIXTURES / "model_replies"
RANK_OK = (REPLIES / "rank_ok.json").read_text(encoding="utf-8")
STORY_TEXT = (FIXTURES / "story.md").read_text(encoding="utf-8")
# 与 STORY_TEXT 的 12 处加粗逐处对应（run 三次分别按语境译竞选/经营/刊登）
STORY_VOCAB = [
    ("two schools of thought", "两种观点"),
    ("run", "竞选"),
    ("be sandwiched between", "被夹在……之间"),
    ("run", "经营"),
    ("say", "发言权"),
    ("school myself in patience", "训练自己的耐心"),
    ("Save your breath", "不必白费口舌"),
    ("feel the blood rush to my face", "感到血涌上脸"),
    ("go without saying", "不言而喻"),
    ("That said", "话虽如此"),
    ("save the day", "挽救局面"),
    ("run", "刊登"),
]


def _vocab_reply() -> str:
    return json.dumps({"items": [{"en": en, "zh": zh} for en, zh in STORY_VOCAB]},
                      ensure_ascii=False)


def _reply(name: str) -> str:
    return (REPLIES / name).read_text(encoding="utf-8")


def _fake_model(monkeypatch, target, responder) -> None:
    """把 target 模块里的 ask_ai_notool 换成本地应答：responder(messages) -> 文本。"""
    async def fake(messages, *args, **kwargs):
        return SimpleNamespace(content=responder(messages))
    monkeypatch.setattr(target, "ask_ai_notool", fake)


def test_real_ocr_reply_parses_into_words(monkeypatch):
    items = loads_object(_reply("ocr_words.json"))[ITEMS_KEY]
    _fake_model(monkeypatch, json_retry, lambda messages: _reply("ocr_words.json"))
    words = asyncio.run(ocr.aijsoner("Saturday"))
    assert len(words) == len(items) == 80
    assert all(w["en"] and w["zh"] and w["score"] is None for w in words)
    assert words[0]["en"] == "Saturday"


def test_real_ocr_text_pairs_with_its_words_reply():
    text = (FIXTURES / "ocr_text.txt").read_text(encoding="utf-8")
    items = loads_object(_reply("ocr_words.json"))[ITEMS_KEY]
    assert text.lstrip().startswith(items[0]["en"])
    assert all(item["en"] in text for item in items[:5])


def test_real_word_fixtures_share_order_and_scoring_state():
    unranked = load_items(str(FIXTURES / "words_ocr.json"))
    ranked = load_items(str(FIXTURES / "words_scored.json"))
    assert len(unranked) == len(ranked) == 40
    assert [it["en"] for it in unranked] == [it["en"] for it in ranked]
    assert not any(has_score(it) for it in unranked)
    assert all(has_score(it) for it in ranked)


def test_score_items_uses_real_rank_reply(monkeypatch):
    payload = loads_object(RANK_OK)[ITEMS_KEY]
    items = [{"en": it["en"], "zh": it["zh"], "score": None} for it in payload]
    expected = {it["en"]: it["score"] for it in payload}
    seen_batches = []

    def responder(messages):
        sent = json.loads(messages[1]["content"])
        seen_batches.append(len(sent))
        return json.dumps({"items": [
            {"en": s["en"], "zh": s["zh"], "score": expected[s["en"]]} for s in sent]},
            ensure_ascii=False)

    _fake_model(monkeypatch, json_retry, responder)
    result = asyncio.run(rank.score_items(items))

    assert seen_batches == [25, 25, 25]  # 3 轮、每轮 1 组
    assert len(result) == 25
    assert [r["score"] for r in result] == [float(expected[i["en"]]) for i in items]
    assert all(i["score"] is None for i in items)  # 不改动传入列表


def test_score_items_keeps_none_when_all_rounds_of_a_group_fail(monkeypatch):
    ranked_fixture = load_items(str(FIXTURES / "words_scored.json"))
    items = [{"en": it["en"], "zh": it["zh"], "score": None}
             for it in ranked_fixture[:30]]
    real_scores = {it["en"]: it["score"] for it in ranked_fixture}
    first_en = items[0]["en"]
    # 固定分组：前 25 条一组、后 5 条一组，避免随机打乱让断言不确定
    monkeypatch.setattr(rank.random, "shuffle", lambda seq: None)

    # 模型单轮只给 1–10 的整数；fixture 里的 7.7 这类是 3 轮平均的结果
    per_round = {en: int(score) for en, score in real_scores.items()}

    def responder(messages):
        sent = json.loads(messages[1]["content"])
        if any(s["en"] == first_en for s in sent):
            raise RuntimeError("请求超时")
        return json.dumps({"items": [
            {"en": s["en"], "zh": s["zh"], "score": per_round[s["en"]]} for s in sent]},
            ensure_ascii=False)

    _fake_model(monkeypatch, json_retry, responder)
    result = asyncio.run(rank.score_items(items))

    assert all(r["score"] is None for r in result[:25])  # 全失败组保留原值
    assert [r["score"] for r in result[25:]] == [
        float(per_round[r["en"]]) for r in result[25:]]


def test_make_stories_writes_real_story_reply(monkeypatch, workspace):
    save_items(load_items(str(FIXTURES / "words_scored.json")),
               paths.item_json_path("images/words.jpg"))
    _fake_model(monkeypatch, story, lambda messages: STORY_TEXT)
    _fake_model(monkeypatch, json_retry, lambda messages: _vocab_reply())

    mdpaths = asyncio.run(story.make_stories(word_num=12, count=1))

    assert len(mdpaths) == 1
    assert Path(mdpaths[0]).parent == Path(paths.md_dir())
    text = Path(mdpaths[0]).read_text(encoding="utf-8")
    assert text.startswith(STORY_TEXT.rstrip("\n") + "\n\n## 词汇清单（12 条）")
    # 表格逐处列出全部 12 条（同一 run 出现三次、译文各不相同，仍各占一行）
    assert text.count("| run |") == 3
    assert "| 被夹在……之间 | be sandwiched between | 经营 | run |" in text
    data = json.loads(Path(paths.story_json_path(mdpaths[0])).read_text(encoding="utf-8"))
    assert data == {
        "story": STORY_TEXT,
        "items": [{"en": en, "zh": zh} for en, zh in STORY_VOCAB],
    }


def test_make_stories_keeps_success_when_other_story_fails(monkeypatch, workspace):
    save_items(load_items(str(FIXTURES / "words_scored.json")),
               paths.item_json_path("images/words.jpg"))
    calls = []

    async def fake(messages, *args, **kwargs):
        calls.append(messages)
        if len(calls) == 1:
            raise RuntimeError("模型超时")
        return SimpleNamespace(content=STORY_TEXT)

    monkeypatch.setattr(story, "ask_ai_notool", fake)
    _fake_model(monkeypatch, json_retry, lambda messages: _vocab_reply())
    mdpaths = asyncio.run(story.make_stories(word_num=8, count=2))

    assert len(calls) == 2
    assert len(mdpaths) == 1
    assert Path(mdpaths[0]).name.endswith("_2.md")


def test_add_blanks_covers_every_bold_in_real_story():
    out = dictation.add_blanks(STORY_TEXT)
    assert len(dictation.BOLD_PATTERN.findall(STORY_TEXT)) == 12
    assert len(dictation.BOLD_PATTERN.findall(out)) == 12  # 原加粗保留
    assert re.findall(r"(\d+)\._+", out) == [str(i) for i in range(1, 13)]


def test_old_dedup_translator_reply_no_longer_passes(monkeypatch, workspace, tmp_path):
    """旧版只按英文去重的 10 项答复不再被接受：12 处加粗要连语境一起逐项确认。"""
    source = tmp_path / "story.md"
    source.write_text(STORY_TEXT, encoding="utf-8")
    Path(paths.story_json_path(str(source))).write_text(
        json.dumps({"story": STORY_TEXT, "items": []}, ensure_ascii=False),
        encoding="utf-8")
    calls = []

    async def fake(messages, *args, **kwargs):
        calls.append(messages)
        return SimpleNamespace(content=_reply("translator_ok.json"))

    monkeypatch.setattr(json_retry, "ask_ai_notool", fake)
    with pytest.raises(ValueError):
        asyncio.run(dictation.dictation_zh(str(source)))
    assert len(calls) == 3  # 追问用满 MAX_ATTEMPTS 后放弃
    assert "context" in json.loads(calls[0][1]["content"])[0]


def test_dictation_zh_translates_each_occurrence_by_context(monkeypatch, workspace, tmp_path):
    """真实故事里 run 出现三次（竞选 / 经营 / 刊登）、say 指发言权，各自按语境翻译。"""
    source = tmp_path / "story.md"
    source.write_text(STORY_TEXT, encoding="utf-8")
    Path(paths.story_json_path(str(source))).write_text(
        json.dumps({"story": STORY_TEXT, "items": []}, ensure_ascii=False),
        encoding="utf-8")
    fixed = {
        "two schools of thought": "两种观点",
        "be sandwiched between": "被夹在……之间",
        "school myself in patience": "训练自己的耐心",
        "Save your breath": "不必白费口舌",
        "feel the blood rush to my face": "感到血涌上脸",
        "go without saying": "不言而喻",
        "That said": "话虽如此",
        "save the day": "挽救局面",
    }
    by_context = {
        "run": [("for president", "竞选"), ("newspaper", "经营"), ("brief report", "刊登")],
        "say": [("final **say**", "发言权")],
    }
    payloads = []

    def responder(messages):
        sent = json.loads(messages[1]["content"])
        payloads.append(sent)
        items = []
        for entry in sent:
            en, context = entry["en"], entry["context"]
            if en in fixed:
                zh = fixed[en]
            else:
                zh = next(z for needle, z in by_context[en] if needle in context)
            items.append({"en": en, "zh": zh})
        return json.dumps({"items": items}, ensure_ascii=False)

    monkeypatch.setattr(dictation, "md_to_pdf", lambda path: path[:-3] + ".pdf")
    _fake_model(monkeypatch, json_retry, responder)
    md_path, _ = asyncio.run(dictation.dictation_zh(str(source)))

    assert len(payloads) == 1
    assert len(payloads[0]) == 12  # 12 处加粗各自带段落语境送译
    assert all(entry["context"].strip() for entry in payloads[0])
    assert len({(e["en"], e["context"]) for e in payloads[0]}) == 12
    out = Path(md_path).read_text(encoding="utf-8")
    assert "**run**" not in out and "**say**" not in out
    assert "**竞选** 2." in out and "**经营** 4." in out and "**刊登** 12." in out
    assert "**发言权** 5." in out
    assert len(re.findall(r"(\d+)\._+", out)) == 12
    # 中文默写版不覆盖原故事
    assert source.read_text(encoding="utf-8") == STORY_TEXT


def test_real_fenced_reply_is_tolerated_without_retry(monkeypatch):
    calls = []

    async def fake(messages, *args, **kwargs):
        calls.append(messages)
        return SimpleNamespace(content=_reply("rank_bad_fenced.txt"))

    monkeypatch.setattr(json_retry, "ask_ai_notool", fake)
    messages = [{"role": "system", "content": "打分"},
                {"role": "user", "content": "25 条"}]
    result = asyncio.run(ask_json_with_retry(
        messages, None, "打分", "en、zh、score", 3,
        parse=lambda items: [int(it.get("score")) for it in items]))

    assert len(calls) == 1
    assert len(result) == 25
    assert all(1 <= score <= 10 for score in result)


def test_real_short_reply_triggers_correction_round(monkeypatch):
    replies = [_reply("rank_bad_count.txt"), RANK_OK]
    snapshots = []

    async def fake(messages, *args, **kwargs):
        snapshots.append(json.loads(json.dumps(messages, ensure_ascii=False)))
        return SimpleNamespace(content=replies[len(snapshots) - 1])

    monkeypatch.setattr(json_retry, "ask_ai_notool", fake)
    messages = [{"role": "system", "content": "打分"},
                {"role": "user", "content": "25 条"}]
    result = asyncio.run(ask_json_with_retry(
        messages, 25, "打分", "en、zh、score", 3,
        parse=lambda items: [int(it.get("score")) for it in items]))

    assert len(result) == 25
    assert len(snapshots) == 2
    # 第二次请求带上上一轮 assistant 原文与纠错指令
    assert snapshots[1][-2]["role"] == "assistant"
    assert snapshots[1][-2]["content"] == replies[0]
    assert "25" in snapshots[1][-1]["content"]
