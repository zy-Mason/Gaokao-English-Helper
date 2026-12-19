# Copyright (C) 2026 Mason 朱懿
"""dev/dsocr 取图逻辑：命令行参数优先于环境变量，缺参数或路径不存在时提示用法。"""
import pytest

from src.dev import dsocr as dev_dsocr

pytestmark = pytest.mark.unit


def test_argv_takes_precedence_over_env(monkeypatch, tmp_path):
    cli = tmp_path / "cli.jpg"
    cli.write_bytes(b"x")
    env = tmp_path / "env.jpg"
    env.write_bytes(b"x")
    monkeypatch.setenv("DSOCR_IMAGE", str(env))
    assert dev_dsocr._resolve_image([str(cli)]) == cli


def test_env_used_when_no_argv(monkeypatch, tmp_path):
    image = tmp_path / "env.jpg"
    image.write_bytes(b"x")
    monkeypatch.setenv("DSOCR_IMAGE", str(image))
    assert dev_dsocr._resolve_image([]) == image


def test_missing_arg_and_env_shows_usage(monkeypatch):
    monkeypatch.delenv("DSOCR_IMAGE", raising=False)
    with pytest.raises(SystemExit, match="用法：python -m src.dev.dsocr"):
        dev_dsocr._resolve_image([])


def test_nonexistent_image_path(monkeypatch, tmp_path):
    monkeypatch.delenv("DSOCR_IMAGE", raising=False)
    missing = tmp_path / "missing.jpg"
    with pytest.raises(SystemExit, match="图片不存在"):
        dev_dsocr._resolve_image([str(missing)])
