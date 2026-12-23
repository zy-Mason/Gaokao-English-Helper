# Copyright (C) 2026 Mason 朱懿
"""日志模块白盒：调整轮转阈值与备份份数，验证文件轮转与份数上限。"""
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
        "geh.log", "geh.log.1", "geh.log.2"]
