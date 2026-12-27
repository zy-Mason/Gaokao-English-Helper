# Copyright (C) 2026 Mason 朱懿
"""日志模块白盒：调整轮转阈值与备份份数，验证各文件独立轮转与份数上限。"""
import logging
from pathlib import Path

import pytest

from src.infra import log as log_mod

pytestmark = pytest.mark.unit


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

    log_dir = Path(tmp_path) / "data" / "logs"
    assert (log_dir / "geh.log").is_file()
    assert (log_dir / "geh.log.1").is_file()
    assert not (log_dir / "geh.log.3").exists()
    assert sorted(path.name for path in log_dir.iterdir()) == [
        "error.log", "geh.log", "geh.log.1", "geh.log.2", "model.log", "timing.log"]


def test_model_log_uses_its_own_rotation_settings(tmp_path, monkeypatch):
    monkeypatch.setattr(log_mod, "_MAX_BYTES", 400)
    monkeypatch.setattr(log_mod, "_BACKUP_COUNT", 2)
    monkeypatch.setattr(log_mod, "_MODEL_MAX_BYTES", 400)
    monkeypatch.setattr(log_mod, "_MODEL_BACKUP_COUNT", 1)
    monkeypatch.setenv(log_mod.LOG_LEVEL_ENV, "INFO")
    log_mod.configure_logging()
    log_mod.attach_file_handler(str(tmp_path))
    logger = logging.getLogger("src.llm.client")
    for index in range(40):
        logger.debug("model-line-%03d %s", index, "x" * 30,
                     extra={"channel": "model"})
    log_mod.detach_file_handler()

    log_dir = Path(tmp_path) / "data" / "logs"
    assert (log_dir / "model.log").is_file()
    assert (log_dir / "model.log.1").is_file()
    assert not (log_dir / "model.log.2").exists()
    assert not (log_dir / "geh.log.1").exists()
    content = (log_dir / "geh.log").read_text(encoding="utf-8")
    assert "model-line-" not in content


def test_secondary_file_failure_is_skipped_while_others_work(tmp_path, monkeypatch):
    original = log_mod._make_file_handler

    def flaky(path, max_bytes, backup_count, filters):
        if path.endswith("model.log"):
            raise OSError("model log unavailable")
        return original(path, max_bytes, backup_count, filters)

    monkeypatch.setattr(log_mod, "_make_file_handler", flaky)
    result = log_mod.attach_file_handler(str(tmp_path))
    try:
        assert result == str(Path(tmp_path) / "data" / "logs" / "geh.log")
        log_dir = Path(tmp_path) / "data" / "logs"
        assert (log_dir / "geh.log").is_file()
        assert (log_dir / "timing.log").is_file()
        assert (log_dir / "error.log").is_file()
        assert not (log_dir / "model.log").exists()
        assert sorted(log_mod._file_handlers) == ["error", "main", "timing"]
    finally:
        log_mod.detach_file_handler()


def test_main_file_failure_degrades_without_any_file_handler(tmp_path, monkeypatch):
    original = log_mod._make_file_handler

    def flaky(path, max_bytes, backup_count, filters):
        if path.endswith("geh.log"):
            raise OSError("main log unavailable")
        return original(path, max_bytes, backup_count, filters)

    monkeypatch.setattr(log_mod, "_make_file_handler", flaky)
    result = log_mod.attach_file_handler(str(tmp_path))
    try:
        assert result is None
        log_dir = Path(tmp_path) / "data" / "logs"
        assert not (log_dir / "geh.log").exists()
        assert not (log_dir / "model.log").exists()
        assert not (log_dir / "timing.log").exists()
        assert not (log_dir / "error.log").exists()
        assert log_mod._file_handlers == {}
    finally:
        log_mod.detach_file_handler()
