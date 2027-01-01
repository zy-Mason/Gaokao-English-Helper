# Copyright (C) 2026 Mason 朱懿
"""Headless 任务 JSON：解析与结构校验纯函数、路径校验与解析结果格式。"""
import json

import pytest

from src.flows import headless

pytestmark = pytest.mark.unit


def _raw(workspace, tasks=None, source_dir=None, image_source=None):
    """构造最小合法任务 JSON 原始值；tasks 缺省为单步 ocr。"""
    raw = {
        "workspace": str(workspace),
        "tasks": [{"action": "ocr"}] if tasks is None else tasks,
    }
    if source_dir is not None:
        raw["source_dir"] = str(source_dir)
    if image_source is not None:
        raw["image_source"] = str(image_source)
    return raw


def test_build_plan_accepts_all_minimal_actions(tmp_path):
    ws = tmp_path / "ws"
    tasks = [
        {"action": "ocr"},
        {"action": "rank"},
        {"action": "writing"},
        {"action": "story", "pool_num": 60, "word_num": 10, "count": 2, "pdf": True},
        {"action": "dictation_en"},
        {"action": "dictation_zh"},
        {"action": "pdf"},
        {"action": "merge"},
        {"action": "clear_scores"},
        {"action": "clear_tags"},
    ]
    plan = headless.build_plan(_raw(ws, tasks, source_dir=tmp_path / "sources"))
    assert plan.workspace == str(ws)
    assert plan.source_dir == str(tmp_path / "sources")
    assert plan.image_source is None
    assert [task.action for task in plan.tasks] == [
        "ocr", "rank", "writing", "story", "dictation_en",
        "dictation_zh", "pdf", "merge", "clear_scores", "clear_tags"]
    story = plan.tasks[3]
    assert (story.pool_num, story.word_num, story.count, story.pdf) == (60, 10, 2, True)


def test_build_plan_without_source_dir():
    plan = headless.build_plan(_raw("/data/ws"))
    assert plan.source_dir is None
    assert plan.image_source is None


def test_build_plan_rejects_removed_full_action():
    with pytest.raises(headless.TaskError) as excinfo:
        headless.build_plan(_raw("/data/ws", [
            {"action": "full", "pool_num": 30, "word_num": 5}]))
    assert "未知 action：full" in str(excinfo.value)


@pytest.mark.parametrize(("raw", "fragment"), [
    ([], "顶层必须是对象"),
    ("text", "顶层必须是对象"),
    ({"workspace": "/data/ws", "tasks": [{"action": "ocr"}], "extra": 1},
     "未知字段：extra"),
    ({"tasks": [{"action": "ocr"}]}, "缺少字段 workspace"),
    ({"workspace": "", "tasks": [{"action": "ocr"}]}, "非空字符串路径"),
    ({"workspace": "relative/ws", "tasks": [{"action": "ocr"}]}, "必须是绝对路径"),
    ({"workspace": 1, "tasks": [{"action": "ocr"}]}, "非空字符串路径"),
    ({"workspace": "/data/ws", "source_dir": "pics", "tasks": [{"action": "ocr"}]},
     "source_dir 必须是绝对路径"),
    # COMPAT-2.0(legacy-headless-image-source): 旧 image_source 结构校验，2.0 移除
    ({"workspace": "/data/ws", "image_source": "pics", "tasks": [{"action": "ocr"}]},
     "image_source 必须是绝对路径"),
    ({"workspace": "/data/ws", "source_dir": "/a", "image_source": "/b",
      "tasks": [{"action": "ocr"}]}, "只能填写一个"),
    ({"workspace": "/data/ws", "tasks": []}, "tasks 必须是非空数组"),
    ({"workspace": "/data/ws", "tasks": "ocr"}, "tasks 必须是非空数组"),
    ({"workspace": "/data/ws", "tasks": [1]}, "第 1 个任务必须是对象"),
    ({"workspace": "/data/ws", "tasks": [{}]}, "缺少字符串字段 action"),
    ({"workspace": "/data/ws", "tasks": [{"action": 1}]}, "缺少字符串字段 action"),
    ({"workspace": "/data/ws", "tasks": [{"action": "unknown"}]}, "未知 action"),
    ({"workspace": "/data/ws", "tasks": [{"action": "ocr", "x": 1}]},
     "第 1 个任务存在未知字段"),
    ({"workspace": "/data/ws", "tasks": [{"action": "story", "word_num": 5}]},
     "缺数字段 pool_num"),
    ({"workspace": "/data/ws", "tasks": [{"action": "story", "pool_num": 5}]},
     "缺数字段 word_num"),
    ({"workspace": "/data/ws",
      "tasks": [{"action": "story", "pool_num": 0, "word_num": 5}]},
     "pool_num 必须是正整数"),
    ({"workspace": "/data/ws",
      "tasks": [{"action": "story", "pool_num": 5, "word_num": True}]},
     "word_num 必须是正整数"),
    ({"workspace": "/data/ws",
      "tasks": [{"action": "story", "pool_num": 5, "word_num": 5, "count": 0}]},
     "count 必须是正整数"),
    ({"workspace": "/data/ws",
      "tasks": [{"action": "story", "pool_num": 5, "word_num": 5, "count": 99}]},
     "count 不能超过"),
    ({"workspace": "/data/ws",
      "tasks": [{"action": "story", "pool_num": 5, "word_num": 5, "pdf": "yes"}]},
     "pdf 必须是布尔值"),
])
def test_build_plan_rejects_invalid_structure(raw, fragment):
    with pytest.raises(headless.TaskError) as excinfo:
        headless.build_plan(raw)
    assert fragment in str(excinfo.value)


def test_format_plan_lists_tasks_and_story_params(tmp_path):
    tasks = [
        {"action": "ocr"},
        {"action": "story", "pool_num": 60, "word_num": 10, "count": 2, "pdf": True},
        {"action": "story", "pool_num": 30, "word_num": 5},
    ]
    plan = headless.build_plan(_raw(tmp_path / "ws", tasks, source_dir=tmp_path / "sources"))
    lines = headless.format_plan(plan, "/data/ws/task.json")
    text = "\n".join(lines)
    assert "任务 JSON：/data/ws/task.json" in lines[0]
    assert f"工作目录：{tmp_path / 'ws'}" in text
    assert f"素材来源：{tmp_path / 'sources'}" in text
    assert "任务数量：3" in text
    assert "1. ocr —— 从 data/source 建立词条库" in text
    assert "候选词条 x=60，抽取词数 y=10，故事篇数 n=2，逐篇转 PDF" in text
    assert "候选词条 x=30，抽取词数 y=5，故事篇数 n=1，不逐篇转 PDF" in text


def test_format_plan_reports_existing_workspace_source_when_no_source(tmp_path):
    plan = headless.build_plan(_raw(tmp_path / "ws"))
    lines = headless.format_plan(plan)
    assert any("素材来源：工作目录已有 data/source" in line for line in lines)
    assert not any(line.startswith("任务 JSON：") for line in lines)


# COMPAT-2.0(legacy-headless-image-source): 旧 image_source 展示，2.0 移除
def test_format_plan_labels_legacy_image_source(tmp_path):
    plan = headless.build_plan(_raw(tmp_path / "ws", image_source=tmp_path / "photos"))
    text = "\n".join(headless.format_plan(plan))
    assert f"素材来源：{tmp_path / 'photos'}（旧版 image_source）" in text


def test_summary_payload_and_format_summary_for_success():
    result = headless.ExecutionResult(
        True, "", "",
        (headless.TaskResult("ocr", True), headless.TaskResult("rank", True)))
    assert headless.summary_payload(result) == {
        "ok": True,
        "stage": "",
        "error": "",
        "tasks": [
            {"action": "ocr", "ok": True, "error": ""},
            {"action": "rank", "ok": True, "error": ""},
        ],
    }
    lines = headless.format_summary(result)
    assert lines[0] == "任务全部完成：共 2 步，全部成功"


def test_summary_payload_and_format_summary_for_failure():
    result = headless.ExecutionResult(
        False, "execute", "boom",
        (headless.TaskResult("ocr", True), headless.TaskResult("rank", False, "boom")))
    payload = headless.summary_payload(result)
    assert payload["ok"] is False and payload["stage"] == "execute"
    lines = headless.format_summary(result)
    assert lines[0] == "任务失败（阶段：任务执行）：boom"
    assert "已执行 2 步，成功 1 步" in lines
    assert any("2. rank —— 失败：boom" in line for line in lines)


def test_read_task_json_parses_valid_file(tmp_path):
    path = tmp_path / "task.json"
    path.write_text(json.dumps({"workspace": "/data/ws", "tasks": []}),
                    encoding="utf-8")
    assert headless.read_task_json(str(path)) == {"workspace": "/data/ws", "tasks": []}


def test_read_task_json_reports_missing_and_broken_files(tmp_path):
    with pytest.raises(headless.TaskError) as missing:
        headless.read_task_json(str(tmp_path / "missing.json"))
    assert "读取任务 JSON 失败" in str(missing.value)
    broken = tmp_path / "broken.json"
    broken.write_text("{broken", encoding="utf-8")
    with pytest.raises(headless.TaskError) as syntax:
        headless.read_task_json(str(broken))
    assert "任务 JSON 语法错误" in str(syntax.value)
    binary = tmp_path / "binary.json"
    binary.write_bytes(b"\xff\xfe\x00bad")
    with pytest.raises(headless.TaskError) as encoding_error:
        headless.read_task_json(str(binary))
    assert "UTF-8" in str(encoding_error.value)


def _workspace_with_source(tmp_path):
    """建一个已有素材的工作目录，返回 (workspace, task_json 路径)。"""
    ws = tmp_path / "ws"
    (ws / "data" / "source").mkdir(parents=True)
    (ws / "data" / "source" / "unit1.jpg").write_bytes(b"img")
    task_file = ws / "task.json"
    task_file.write_text("{}", encoding="utf-8")
    return ws, task_file


def test_validate_task_file_accepts_json_inside_workspace(tmp_path):
    ws, task_file = _workspace_with_source(tmp_path)
    plan = headless.build_plan(_raw(ws))
    assert headless.validate_task_file(str(task_file), plan) == str(task_file)


def test_validate_task_file_accepts_json_outside_workspace(tmp_path):
    ws, _ = _workspace_with_source(tmp_path)
    outside = tmp_path / "task.json"
    outside.write_text("{}", encoding="utf-8")
    plan = headless.build_plan(_raw(ws))
    assert headless.validate_task_file(str(outside), plan) == str(outside)


# COMPAT-2.0(legacy-images-migration): 旧版根目 images 视为已有素材，2.0 移除
def test_validate_task_file_accepts_legacy_images_workspace(tmp_path):
    ws = tmp_path / "ws"
    (ws / "images").mkdir(parents=True)
    (ws / "images" / "unit1.jpg").write_bytes(b"img")
    task_file = ws / "task.json"
    task_file.write_text("{}", encoding="utf-8")
    plan = headless.build_plan(_raw(ws))
    assert headless.validate_task_file(str(task_file), plan) == str(task_file)


def test_validate_task_file_accepts_outside_json_and_source_dir(tmp_path):
    ws = tmp_path / "ws"
    ws.mkdir()
    outside = tmp_path / "task.json"
    outside.write_text("{}", encoding="utf-8")
    sources = tmp_path / "sources"
    sources.mkdir()
    (sources / "a.jpg").write_bytes(b"img")
    (sources / "a.txt").write_text("x", encoding="utf-8")
    plan = headless.build_plan(_raw(ws, source_dir=sources))
    assert headless.validate_task_file(str(outside), plan) == str(outside)


# COMPAT-2.0(legacy-headless-image-source): 旧 image_source 校验与兼容，2.0 移除
def test_validate_task_file_accepts_outside_image_source(tmp_path):
    ws = tmp_path / "ws"
    ws.mkdir()
    outside = tmp_path / "task.json"
    outside.write_text("{}", encoding="utf-8")
    photos = tmp_path / "photos"
    photos.mkdir()
    (photos / "a.jpg").write_bytes(b"img")
    plan = headless.build_plan(_raw(ws, image_source=photos))
    assert headless.validate_task_file(str(outside), plan) == str(outside)


def test_validate_task_file_rejects_relative_or_empty_path(tmp_path):
    ws, _ = _workspace_with_source(tmp_path)
    plan = headless.build_plan(_raw(ws))
    with pytest.raises(headless.TaskError) as relative:
        headless.validate_task_file("task.json", plan)
    assert "绝对路径" in str(relative.value)
    with pytest.raises(headless.TaskError) as empty:
        headless.validate_task_file("   ", plan)
    assert "不能为空" in str(empty.value)


def test_validate_task_file_rejects_missing_json_and_workspace(tmp_path):
    ws, _ = _workspace_with_source(tmp_path)
    plan = headless.build_plan(_raw(ws))
    with pytest.raises(headless.TaskError) as missing:
        headless.validate_task_file(str(ws / "missing.json"), plan)
    assert "不存在或不是文件" in str(missing.value)
    gone = tmp_path / "gone"
    gone_plan = headless.build_plan(_raw(gone))
    with pytest.raises(headless.TaskError) as no_ws:
        headless.validate_task_file(str(gone / "task.json"), gone_plan)
    assert "工作目录不存在" in str(no_ws.value)


def test_validate_task_file_requires_source_for_ocr(tmp_path):
    ws = tmp_path / "ws"
    ws.mkdir()
    task_file = ws / "task.json"
    task_file.write_text("{}", encoding="utf-8")
    plan = headless.build_plan(_raw(ws))
    with pytest.raises(headless.TaskError) as no_source:
        headless.validate_task_file(str(task_file), plan)
    assert "未提供 source_dir" in str(no_source.value)


def test_validate_task_file_treats_empty_source_dir_as_missing(tmp_path):
    ws = tmp_path / "ws"
    (ws / "data" / "source").mkdir(parents=True)
    task_file = ws / "task.json"
    task_file.write_text("{}", encoding="utf-8")
    plan = headless.build_plan(_raw(ws))
    with pytest.raises(headless.TaskError) as no_source:
        headless.validate_task_file(str(task_file), plan)
    assert "没有可用素材" in str(no_source.value)


def test_validate_task_file_allows_tasks_without_ocr_when_no_source(tmp_path):
    ws = tmp_path / "ws"
    ws.mkdir()
    task_file = ws / "task.json"
    task_file.write_text("{}", encoding="utf-8")
    plan = headless.build_plan(_raw(ws, [{"action": "rank"}]))
    assert headless.validate_task_file(str(task_file), plan) == str(task_file)


def test_validate_task_file_accepts_outside_source_dir_outside_workspace(tmp_path):
    ws = tmp_path / "ws"
    ws.mkdir()
    task_file = ws / "task.json"
    task_file.write_text("{}", encoding="utf-8")
    sources = tmp_path / "sources"
    sources.mkdir()
    (sources / "a.md").write_text("# 标题", encoding="utf-8")
    plan = headless.build_plan(_raw(ws, source_dir=sources))
    assert headless.validate_task_file(str(task_file), plan) == str(task_file)


def test_validate_task_file_rejects_bad_source_dir(tmp_path):
    ws = tmp_path / "ws"
    ws.mkdir()
    task_file = ws / "task.json"
    task_file.write_text("{}", encoding="utf-8")
    missing = tmp_path / "missing_sources"
    plan = headless.build_plan(_raw(ws, source_dir=missing))
    with pytest.raises(headless.TaskError) as no_dir:
        headless.validate_task_file(str(task_file), plan)
    assert "素材来源目录不存在" in str(no_dir.value)
    empty = tmp_path / "empty_sources"
    empty.mkdir()
    plan = headless.build_plan(_raw(ws, source_dir=empty))
    with pytest.raises(headless.TaskError) as no_files:
        headless.validate_task_file(str(task_file), plan)
    assert "没有图片或 txt/md" in str(no_files.value)


# COMPAT-2.0(legacy-headless-image-source): 旧图片目录校验提示，2.0 移除
def test_validate_task_file_rejects_bad_image_source(tmp_path):
    ws = tmp_path / "ws"
    ws.mkdir()
    task_file = ws / "task.json"
    task_file.write_text("{}", encoding="utf-8")
    missing = tmp_path / "missing_photos"
    plan = headless.build_plan(_raw(ws, image_source=missing))
    with pytest.raises(headless.TaskError) as no_dir:
        headless.validate_task_file(str(task_file), plan)
    assert "图片来源目录不存在" in str(no_dir.value)
    empty = tmp_path / "empty_photos"
    empty.mkdir()
    plan = headless.build_plan(_raw(ws, image_source=empty))
    with pytest.raises(headless.TaskError) as no_images:
        headless.validate_task_file(str(task_file), plan)
    assert "没有图片" in str(no_images.value)


# COMPAT-2.0(legacy-headless-image-source): 显式 image_source 即使工作目录已有素材也校验，2.0 移除
def test_workspace_with_existing_legacy_images_still_validates_image_source(tmp_path):
    ws = tmp_path / "ws"
    (ws / "images").mkdir(parents=True)
    (ws / "images" / "unit1.jpg").write_bytes(b"img")
    task_file = ws / "task.json"
    task_file.write_text("{}", encoding="utf-8")
    plan = headless.build_plan(_raw(ws, image_source=tmp_path / "missing_photos"))
    with pytest.raises(headless.TaskError) as missing:
        headless.validate_task_file(str(task_file), plan)
    assert "图片来源目录不存在" in str(missing.value)


def test_workspace_with_existing_source_still_validates_source_dir(tmp_path):
    ws, task_file = _workspace_with_source(tmp_path)
    plan = headless.build_plan(_raw(ws, source_dir=tmp_path / "missing_sources"))
    with pytest.raises(headless.TaskError) as missing:
        headless.validate_task_file(str(task_file), plan)
    assert "素材来源目录不存在" in str(missing.value)
