# Copyright (C) 2026 Mason 朱懿
"""统一日志：分层级别、环境变量、缓冲落盘、轮转、调用追踪与模型客户端日志。"""
import asyncio
import io
import logging
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

from src import main_web
from src.core.schema import new_item
from src.flows import dictation, ocr, rank, story
from src.infra import config
from src.infra import log as log_mod
from src.infra import paths
from src.llm import client

pytestmark = pytest.mark.unit

_LAYER_LOGGERS = ("src.infra", "src.core", "src.flows", "src.llm",
                  "src.main_cli", "src.main_web")


@pytest.fixture(autouse=True)
def _clean_logging():
    """每个用例结束后还原全局 logging 状态，避免处理器与级别串到其他用例。"""
    yield
    log_mod.disable_call_trace()
    log_mod.detach_file_handler()
    base = logging.getLogger("src")
    for handler in list(base.handlers):
        base.removeHandler(handler)
        handler.close()
    base.setLevel(logging.NOTSET)
    base.propagate = True
    for name in _LAYER_LOGGERS:
        logging.getLogger(name).setLevel(logging.NOTSET)
    logging.getLogger("src.call_trace").setLevel(logging.NOTSET)
    main_web._WEB_LOG_HANDLER = None
    with main_web._LOG_LOCK:
        main_web._LOG_LINES.clear()
        main_web._RECENT_PRINT_LINES.clear()
        main_web._RECENT_LOG_MESSAGES.clear()
    base.addHandler(logging.NullHandler())


def _read_log(workspace: str) -> str:
    return Path(workspace, "data", "logs", "geh.log").read_text(encoding="utf-8")


def test_configure_applies_env_levels_and_layer_override(monkeypatch):
    monkeypatch.setenv(log_mod.LOG_LEVEL_ENV, "WARNING")
    monkeypatch.setenv(log_mod.LAYER_LEVEL_ENV_PREFIX + "FLOWS", "DEBUG")
    monkeypatch.setenv(log_mod.CONSOLE_LEVEL_ENV, "INFO")
    monkeypatch.setenv(log_mod.FILE_LEVEL_ENV, "DEBUG")
    log_mod.configure_logging()

    base = logging.getLogger("src")
    assert base.level == logging.WARNING
    assert base.propagate is False
    assert logging.getLogger("src.flows").level == logging.DEBUG
    assert logging.getLogger("src.core").level == logging.NOTSET
    assert log_mod._console_handler is not None
    assert log_mod._console_handler.level == logging.INFO
    assert log_mod._file_level == logging.DEBUG


def test_configure_debug_compat_numeric_and_invalid_level_warn(tmp_path, monkeypatch):
    monkeypatch.setenv("DEBUG", "true")
    log_mod.configure_logging()
    assert logging.getLogger("src").level == logging.DEBUG

    monkeypatch.delenv("DEBUG")
    monkeypatch.setenv(log_mod.LOG_LEVEL_ENV, "10")
    log_mod.configure_logging()
    assert logging.getLogger("src").level == logging.DEBUG

    monkeypatch.setenv(log_mod.LOG_LEVEL_ENV, "verbose")
    log_mod.configure_logging()
    assert logging.getLogger("src").level == logging.INFO
    assert log_mod.attach_file_handler(str(tmp_path)) is not None
    log_mod.detach_file_handler()
    content = _read_log(str(tmp_path))
    assert log_mod.LOG_LEVEL_ENV in content
    assert "无效" in content


def test_file_log_buffers_early_records_and_filters_layers(tmp_path, monkeypatch):
    monkeypatch.setenv(log_mod.LOG_LEVEL_ENV, "INFO")
    monkeypatch.setenv(log_mod.LAYER_LEVEL_ENV_PREFIX + "FLOWS", "DEBUG")
    monkeypatch.setenv(log_mod.FILE_LEVEL_ENV, "DEBUG")
    log_mod.configure_logging()
    logging.getLogger("src.flows.demo").info("early-record")
    logging.getLogger("src.flows.demo").debug("flows-visible")
    logging.getLogger("src.core.demo").debug("core-hidden")
    assert not (tmp_path / "data" / "logs" / "geh.log").exists()

    log_path = log_mod.attach_file_handler(str(tmp_path))
    assert log_path == str(tmp_path / "data" / "logs" / "geh.log")
    logging.getLogger("src.flows.demo").info("after-attach")
    log_mod.detach_file_handler()

    content = Path(log_path).read_text(encoding="utf-8")
    assert "early-record" in content
    assert "flows-visible" in content
    assert "after-attach" in content
    assert "core-hidden" not in content
    assert "日志文件已启用" in content


def test_file_rotates_and_keeps_bounded_backups(tmp_path, monkeypatch):
    monkeypatch.setattr(log_mod, "_MAX_BYTES", 400)
    monkeypatch.setattr(log_mod, "_BACKUP_COUNT", 2)
    monkeypatch.setenv(log_mod.LOG_LEVEL_ENV, "INFO")
    log_mod.configure_logging()
    log_mod.attach_file_handler(str(tmp_path))
    logger = logging.getLogger("src.rotation.test")
    for index in range(80):
        logger.info("rotation-line-%03d %s", index, "x" * 30)
    log_mod.detach_file_handler()

    log_dir = tmp_path / "data" / "logs"
    assert (log_dir / "geh.log").is_file()
    assert (log_dir / "geh.log.1").is_file()
    assert not (log_dir / "geh.log.3").exists()
    assert sorted(path.name for path in log_dir.iterdir()) == [
        "geh.log", "geh.log.1", "geh.log.2"]


def test_attach_file_handler_handles_empty_workspace_and_io_error(tmp_path, monkeypatch):
    monkeypatch.setenv(log_mod.LOG_LEVEL_ENV, "INFO")
    log_mod.configure_logging()
    assert log_mod.attach_file_handler("") is None
    blocker = tmp_path / "data"
    blocker.write_text("not a dir", encoding="utf-8")
    assert log_mod.attach_file_handler(str(tmp_path)) is None
    log_mod.detach_file_handler()  # 未挂盘时重复调用也无害


def test_attach_file_handler_switch_failure_detaches_old_handler(tmp_path, monkeypatch):
    monkeypatch.setenv(log_mod.LOG_LEVEL_ENV, "INFO")
    log_mod.configure_logging()
    first = log_mod.attach_file_handler(str(tmp_path / "ws1"))
    assert first is not None
    logging.getLogger("src.switch").info("first-line")
    bad = tmp_path / "ws2"
    bad.mkdir()
    (bad / "data").write_text("block", encoding="utf-8")

    assert log_mod.attach_file_handler(str(bad)) is None
    logging.getLogger("src.switch").info("after-fail")
    log_mod.detach_file_handler()

    first_text = Path(first).read_text(encoding="utf-8")
    assert "first-line" in first_text
    assert "after-fail" not in first_text


def test_attach_auto_configures_and_configure_rebuilds_handlers(tmp_path, monkeypatch):
    monkeypatch.setenv(log_mod.LOG_LEVEL_ENV, "INFO")
    assert log_mod.attach_file_handler(str(tmp_path)) is not None
    log_mod.configure_logging()
    assert log_mod._file_handler is None
    base = logging.getLogger("src")
    assert sum(isinstance(h, logging.StreamHandler) for h in base.handlers) == 1


def test_pending_buffer_drops_oldest_when_full():
    handler = log_mod._PendingBufferHandler(capacity=2)
    for index in range(3):
        handler.emit(logging.LogRecord(
            "src.demo", logging.INFO, __file__, 1, str(index), (), None))
    assert [record.getMessage() for record in handler.drain()] == ["1", "2"]


def test_attach_file_handler_switches_workspace(tmp_path, monkeypatch):
    monkeypatch.setenv(log_mod.LOG_LEVEL_ENV, "INFO")
    log_mod.configure_logging()
    first = log_mod.attach_file_handler(str(tmp_path / "ws1"))
    logging.getLogger("src.switch").info("first-ws")
    second = log_mod.attach_file_handler(str(tmp_path / "ws2"))
    logging.getLogger("src.switch").info("second-ws")
    log_mod.detach_file_handler()

    assert first is not None and second is not None and first != second
    assert "first-ws" in Path(first).read_text(encoding="utf-8")
    assert "second-ws" in Path(second).read_text(encoding="utf-8")
    assert "second-ws" not in Path(first).read_text(encoding="utf-8")


def test_call_trace_logs_project_functions_to_file(tmp_path, monkeypatch):
    monkeypatch.setenv(log_mod.TRACE_ENV, "1")
    monkeypatch.setenv(log_mod.LOG_LEVEL_ENV, "INFO")
    previous = sys.getprofile()
    log_mod.configure_logging()
    log_mod.attach_file_handler(str(tmp_path))

    assert logging.getLogger("src").level == logging.INFO
    assert logging.getLogger("src.call_trace").level == log_mod.TRACE_LEVEL
    assert sys.getprofile() is not None
    paths.validate_workspace(str(tmp_path))
    log_mod.disable_call_trace()
    assert sys.getprofile() == previous
    log_mod.detach_file_handler()

    content = _read_log(str(tmp_path))
    assert "调用" in content
    assert "validate_workspace" in content
    assert "paths.py" in content
    assert not log_mod._is_traceable(log_mod.__file__)
    assert log_mod._is_traceable(paths.__file__)


def test_trace_redacts_sensitive_arguments(tmp_path, monkeypatch):
    monkeypatch.setenv(log_mod.TRACE_ENV, "1")
    monkeypatch.setenv(log_mod.LOG_LEVEL_ENV, "INFO")
    log_mod.configure_logging()
    log_mod.attach_file_handler(str(tmp_path))
    old = (client._API_KEY, client._BASE_URL, client._MODEL, client._client)
    try:
        client.configure("sk-SUPERSECRET-123456", "https://example.com/", "test-model")
        config.resolve_settings(None, {"api_key": "sk-ANOTHER-SECRET-7890"})
    finally:
        client._API_KEY, client._BASE_URL, client._MODEL, client._client = old
        log_mod.disable_call_trace()
        log_mod.detach_file_handler()

    content = _read_log(str(tmp_path))
    assert "sk-SUPERSECRET-123456" not in content
    assert "sk-ANOTHER-SECRET-7890" not in content
    assert "configure" in content
    assert "已脱敏" in content or "***" in content


def test_enable_call_trace_is_idempotent_and_disable_is_safe():
    previous = sys.getprofile()
    log_mod.configure_logging()
    log_mod.enable_call_trace()
    log_mod.enable_call_trace()
    assert sys.getprofile() is not None
    log_mod.disable_call_trace()
    log_mod.disable_call_trace()
    assert sys.getprofile() == previous


def test_task_context_prefixes_and_isolates_async_tasks(tmp_path, monkeypatch):
    monkeypatch.setenv(log_mod.LOG_LEVEL_ENV, "INFO")
    log_mod.configure_logging()
    logger = logging.getLogger("src.flows.demo")

    with log_mod.task_context("早期"):
        logger.info("缓冲内任务消息")
    log_mod.attach_file_handler(str(tmp_path))

    async def worker(label: str) -> None:
        with log_mod.task_context(label):
            await asyncio.sleep(0.01)
            logger.info("任务消息 %s", label)

    async def run_both() -> None:
        await asyncio.gather(worker("任务A"), worker("任务B"))

    asyncio.run(run_both())
    logger.info("无任务消息")
    log_mod.detach_file_handler()

    content = _read_log(str(tmp_path))
    assert "[早期]: 缓冲内任务消息" in content
    assert any("[任务A]" in line and "任务消息 任务A" in line
               and "[任务B]" not in line for line in content.splitlines())
    assert any("[任务B]" in line and "任务消息 任务B" in line
               and "[任务A]" not in line for line in content.splitlines())
    assert any("无任务消息" in line and "[" not in line
               for line in content.splitlines())


def test_web_log_handler_formats_context_and_dedups_print(capsys):
    with main_web._LOG_LOCK:
        main_web._LOG_LINES.clear()
        main_web._RECENT_PRINT_LINES.clear()
        main_web._RECENT_LOG_MESSAGES.clear()
    log_mod.configure_logging()
    main_web._attach_web_log_handler()
    main_web._attach_web_log_handler()  # 重复调用不叠加
    base = logging.getLogger("src")
    assert sum(isinstance(handler, main_web._WebLogHandler)
               for handler in base.handlers) == 1
    try:
        main_web._append_log("重复消息", from_stdout=True)
        with log_mod.task_context("Web任务"):
            logging.getLogger("src.flows.demo").info("重复消息")
            logging.getLogger("src.flows.demo").info("页面日志消息")
        skipped = logging.LogRecord(
            "src.main_web", logging.INFO, __file__, 1, "跳过页面", (), None)
        setattr(skipped, "geh_skip_web", True)
        main_web._WEB_LOG_HANDLER.handle(skipped)
        with main_web._LOG_LOCK:
            lines = [line for _, line in main_web._LOG_LINES]
        assert lines.count("重复消息") == 1
        assert any("[Web任务]" in line and "页面日志消息" in line
                   and "INFO" in line and "src.flows.demo" in line
                   for line in lines)
        assert not any("跳过页面" in line for line in lines)
    finally:
        if main_web._WEB_LOG_HANDLER is not None:
            base.removeHandler(main_web._WEB_LOG_HANDLER)
            main_web._WEB_LOG_HANDLER = None
        with main_web._LOG_LOCK:
            main_web._LOG_LINES.clear()
            main_web._RECENT_PRINT_LINES.clear()
            main_web._RECENT_LOG_MESSAGES.clear()


def test_web_log_handler_filters_trace_and_dedups_prefix_and_print(capsys):
    with main_web._LOG_LOCK:
        main_web._LOG_LINES.clear()
        main_web._RECENT_PRINT_LINES.clear()
        main_web._RECENT_LOG_MESSAGES.clear()
    log_mod.configure_logging()
    main_web._attach_web_log_handler()
    base = logging.getLogger("src")
    handler = main_web._WEB_LOG_HANDLER
    assert handler is not None and handler.level == logging.DEBUG
    try:
        # TRACE 调用日志不进网页
        trace_logger = logging.getLogger("src.call_trace")
        trace_logger.setLevel(log_mod.TRACE_LEVEL)
        trace_logger.log(log_mod.TRACE_LEVEL, "trace-不应进网页")

        logger = logging.getLogger("src.flows.demo")
        # print 先到、日志仅追加耗时候缀：保留 print 行，跳过日志行
        main_web._append_log("Markdown 已保存：a.md", from_stdout=True)
        logger.info("Markdown 已保存：a.md（耗时 0.10 秒）")
        # 一次 print 只抑制一条重复日志，后续重复日志仍应显示带级别的时间行
        main_web._append_log("重复消息", from_stdout=True)
        logger.info("重复消息")
        logger.info("重复消息")
        # 日志先到、随后 print 同一内容：保留带耗时的日志行，抑制重复 print
        logger.info("PDF 已生成：b.pdf（耗时 0.20 秒）")
        main_web._Tee(io.StringIO()).write("PDF 已生成：b.pdf\n")
        # 畸形记录不能从 handler 逃逸出异常
        malformed = logging.LogRecord(
            "src.demo", logging.INFO, __file__, 1, "%s %s", ("only",), None)
        handler.handle(malformed)
        capsys.readouterr()

        with main_web._LOG_LOCK:
            lines = [line for _, line in main_web._LOG_LINES]
        assert not any("trace-不应进网页" in line for line in lines)
        assert [line for line in lines if "Markdown 已保存" in line] == [
            "Markdown 已保存：a.md"]
        repeat_lines = [line for line in lines if "重复消息" in line]
        assert len(repeat_lines) == 2
        assert any(line == "重复消息" for line in repeat_lines)
        assert any("INFO" in line and "src.flows.demo" in line
                   for line in repeat_lines)
        pdf_lines = [line for line in lines if "PDF 已生成：b.pdf" in line]
        assert len(pdf_lines) == 1
        assert "INFO" in pdf_lines[0] and "耗时 0.20 秒" in pdf_lines[0]
    finally:
        if main_web._WEB_LOG_HANDLER is not None:
            base.removeHandler(main_web._WEB_LOG_HANDLER)
            main_web._WEB_LOG_HANDLER = None
        with main_web._LOG_LOCK:
            main_web._LOG_LINES.clear()
            main_web._RECENT_PRINT_LINES.clear()
            main_web._RECENT_LOG_MESSAGES.clear()


def test_story_to_pdf_logs_pdf_task_context_and_failure(workspace, monkeypatch):
    monkeypatch.setenv(log_mod.LOG_LEVEL_ENV, "INFO")
    log_mod.configure_logging()
    log_mod.attach_file_handler(workspace)
    md1 = Path(paths.md_dir()) / "s1.md"
    md2 = Path(paths.md_dir()) / "s2.md"
    md1.write_text("a", encoding="utf-8")
    md2.write_text("b", encoding="utf-8")
    fail_on = {"path": ""}

    async def fake_make_stories(word_num: int, pool_num: int | None = None,
                                count: int = 1) -> list[str]:
        return [str(md1), str(md2)]

    def fake_pdf(path: str) -> str:
        logging.getLogger("src.infra.pdf").info("转换测试 PDF：%s", Path(path).name)
        if path == fail_on["path"]:
            raise RuntimeError("pdf boom")
        return str(Path(paths.pdf_dir()) / (Path(path).stem + ".pdf"))

    monkeypatch.setattr(story, "make_stories", fake_make_stories)
    monkeypatch.setattr(story, "md_to_pdf", fake_pdf)
    asyncio.run(story.story_to_pdf(2))
    fail_on["path"] = str(md2)
    with pytest.raises(RuntimeError, match="pdf boom"):
        asyncio.run(story.story_to_pdf(2))
    log_mod.detach_file_handler()

    content = _read_log(workspace)
    assert "[PDF 1/2]: 转换测试 PDF：s1.md" in content
    assert "[PDF 2/2]: 转换测试 PDF：s2.md" in content
    assert "[PDF 2/2]: 故事转 PDF 失败（第 2/2 篇" in content


def test_ocr_and_rank_log_task_context(workspace, monkeypatch):
    monkeypatch.setenv(log_mod.LOG_LEVEL_ENV, "INFO")
    log_mod.configure_logging()
    log_mod.attach_file_handler(workspace)
    image = Path(paths.images_dir()) / "a.jpg"
    image.write_bytes(b"x")

    async def fake_process(picpath: str) -> list[dict[str, object]]:
        logging.getLogger("src.flows.ocr").info("fake-ocr-log")
        return [new_item("hello", "你好")]

    monkeypatch.setattr(ocr, "process_images", fake_process)
    asyncio.run(ocr.recognize_dir(paths.images_dir(), paths.json_dir()))

    monkeypatch.setattr(rank, "ROUNDS", 1)
    monkeypatch.setattr(rank, "BATCH_SIZE", 10)

    async def fake_retry(messages: object, expected: int, what: str, fields: str,
                         max_attempts: int, parse: object,
                         expected_en: object = None) -> list[int]:
        logging.getLogger("src.flows.rank").info("fake-rank-log")
        return [5 for _ in range(expected)]

    monkeypatch.setattr(rank, "ask_json_with_retry", fake_retry)
    asyncio.run(rank.score_items([new_item("a", "甲"), new_item("b", "乙")]))
    log_mod.detach_file_handler()

    content = _read_log(workspace)
    assert "[识别 1/1]: fake-ocr-log" in content
    assert "[打分 第1轮 1/1组]: fake-rank-log" in content


def test_dictation_zh_pdf_logs_pdf_task_context(workspace, monkeypatch):
    monkeypatch.setenv(log_mod.LOG_LEVEL_ENV, "INFO")
    log_mod.configure_logging()
    log_mod.attach_file_handler(workspace)
    source = Path(paths.md_dir()) / "story.md"
    source.write_text("critics said **hello world**", encoding="utf-8")

    async def fake_translate(entries: list[tuple[str, str]]) -> dict[tuple[str, str], str]:
        return {entry: "你好世界" for entry in entries}

    def fake_pdf(path: str) -> str:
        logging.getLogger("src.infra.pdf").info("默写测试 PDF：%s", Path(path).name)
        return str(Path(paths.pdf_dir()) / "story_dictation_zh.pdf")

    monkeypatch.setattr(dictation, "_translate", fake_translate)
    monkeypatch.setattr(dictation, "md_to_pdf", fake_pdf)
    asyncio.run(dictation.dictation_zh(str(source)))
    log_mod.detach_file_handler()

    content = _read_log(workspace)
    assert "[PDF 1/1]: 默写测试 PDF：story_dictation_zh.md" in content


def test_short_repr_truncates_and_handles_broken_repr():
    class _Broken:
        def __repr__(self) -> str:
            raise RuntimeError("no repr")

    assert log_mod._short_repr(_Broken()) == "<repr 失败>"
    text = log_mod._short_repr("a" * 200 + "\n")
    assert len(text) <= 100
    assert text.endswith("...")


class _FakeClient:
    """假模型客户端：成功返回固定响应或抛出指定异常。"""

    def __init__(self, response: object = None, error: Exception | None = None) -> None:
        self._response = response
        self._error = error
        self.chat = SimpleNamespace(completions=self)

    async def create(self, **kwargs: object) -> object:
        if self._error is not None:
            raise self._error
        return self._response


def test_client_logs_usage_reasoning_and_request_failure(tmp_path, monkeypatch):
    monkeypatch.setenv(log_mod.LOG_LEVEL_ENV, "DEBUG")
    monkeypatch.setenv("DEBUG", "true")
    log_mod.configure_logging()
    log_mod.attach_file_handler(str(tmp_path))

    usage = SimpleNamespace(
        prompt_cache_hit_tokens=3, prompt_cache_miss_tokens=4, total_tokens=10,
        completion_tokens=6,
        completion_tokens_details=SimpleNamespace(
            reasoning_tokens=2, safety_tokens=1))
    message = SimpleNamespace(content="hello", reasoning_content="thinking" * 1000)
    response = SimpleNamespace(usage=usage, choices=[SimpleNamespace(message=message)])
    monkeypatch.setattr(client, "_get_client", lambda: _FakeClient(response=response))
    answer = asyncio.run(client.ask_ai_notool(
        [{"role": "user", "content": "hi"}], reasoning_effort="low"))
    assert answer.content == "hello"

    # 无 usage、无 reasoning_content 的分支也不应报错
    no_usage = SimpleNamespace(
        usage=None, choices=[SimpleNamespace(message=SimpleNamespace(content="ok"))])
    client._log_usage(no_usage, 0.1, "low", "json_object")

    monkeypatch.setattr(
        client, "_get_client", lambda: _FakeClient(error=RuntimeError("boom")))
    with pytest.raises(RuntimeError, match="boom"):
        asyncio.run(client.ask_ai_notool([{"role": "user", "content": "hi"}]))
    log_mod.detach_file_handler()

    content = _read_log(str(tmp_path))
    assert "模型调用完成" in content
    assert "模型推理内容" in content
    assert "已截断" in content
    assert "模型请求失败" in content
    assert "RuntimeError: boom" in content


def test_client_configure_logs_without_api_key(tmp_path, monkeypatch):
    monkeypatch.setenv(log_mod.LOG_LEVEL_ENV, "INFO")
    log_mod.configure_logging()
    log_mod.attach_file_handler(str(tmp_path))
    old = (client._API_KEY, client._BASE_URL, client._MODEL, client._client)
    try:
        client.configure("sk-secret-value", "https://example.com/", "test-model")
    finally:
        client._API_KEY, client._BASE_URL, client._MODEL, client._client = old
        log_mod.detach_file_handler()

    content = _read_log(str(tmp_path))
    assert "模型配置已更新" in content
    assert "sk-secret-value" not in content
