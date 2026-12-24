# Copyright (C) 2026 Mason 朱懿
"""真实入口冒烟：用子进程按文档命令启动 CLI / Web，验证 `__main__` 分支与依赖预检。

单元测试都是导入模块后直接调用函数，会绕过 `__package__` 守卫、`if __name__ == "__main__"`
里的依赖预检与启动顺序；这里用临时目录放最小第三方 stub，在子进程里真正跑一遍入口。
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[3]
pytestmark = pytest.mark.integration


def _write_stubs(root: Path) -> Path:
    """在临时目录写入 openai / pdfpecker / nicegui 的最小 stub，并返回该目录。"""
    stubs = root / "stubs"
    openai_types = stubs / "openai" / "types"
    openai_types.mkdir(parents=True)
    (stubs / "openai" / "__init__.py").write_text(
        "class AsyncOpenAI:\n"
        "    def __init__(self, *args, **kwargs):\n"
        "        pass\n",
        encoding="utf-8",
    )
    (openai_types / "__init__.py").write_text("", encoding="utf-8")
    (openai_types / "chat.py").write_text(
        "class ChatCompletionMessage:\n"
        "    pass\n",
        encoding="utf-8",
    )
    (stubs / "pdfpecker.py").write_text("", encoding="utf-8")
    (stubs / "nicegui.py").write_text(
        "class _UI:\n"
        "    def __getattr__(self, name):\n"
        "        def component(*args, **kwargs):\n"
        "            if name == 'page':\n"
        "                return lambda func: func\n"
        "            return None\n"
        "        return component\n"
        "\n"
        "    def run(self, *args, **kwargs):\n"
        "        print('STUB_NICEGUI_RUN')\n"
        "\n"
        "ui = _UI()\n",
        encoding="utf-8",
    )
    return stubs


def _run_entry(module: str, stubs: Path, stdin: str = "") -> subprocess.CompletedProcess[str]:
    """在仓库根目录用文档里的模块方式启动入口，并注入 stub 依赖。"""
    env = os.environ.copy()
    old_path = env.get("PYTHONPATH", "")
    env["PYTHONPATH"] = str(stubs) + (os.pathsep + old_path if old_path else "")
    return subprocess.run(
        [sys.executable, "-m", module],
        cwd=ROOT,
        env=env,
        input=stdin,
        text=True,
        encoding="utf-8",
        errors="replace",
        capture_output=True,
        timeout=30,
    )


class _ModelsHandler(BaseHTTPRequestHandler):
    """只响应 /models 的本地假服务，供入口的 API Key 校验通过。"""

    def do_GET(self) -> None:  # noqa: N802
        if self.path != "/models":
            self.send_response(404)
            self.end_headers()
            return
        body = b'{"data": []}'
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format: str, *args: object) -> None:
        pass


def test_cli_entry_smoke(tmp_path: Path) -> None:
    """真实 CLI 入口：预检通过、读取工作目录与配置、进入菜单并正常退出。"""
    stubs = _write_stubs(tmp_path)
    workspace = tmp_path / "workspace"
    (workspace / "images").mkdir(parents=True)
    server = ThreadingHTTPServer(("127.0.0.1", 0), _ModelsHandler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        (workspace / "geh_settings.json").write_text(
            json.dumps({
                "api_key": "test-key",
                "base_url": f"http://127.0.0.1:{server.server_port}/",
                "model": "deepseek-chat",
                "prompts": {},
            }),
            encoding="utf-8",
        )
        result = _run_entry("src.main_cli", stubs, f"{workspace}\n0\n")
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=5)

    output = result.stdout + result.stderr
    assert result.returncode == 0, output
    assert "启动前检查（命令行）：第三方依赖通过" in result.stdout
    assert "已退出" in result.stdout
    assert "Traceback" not in output


def test_web_entry_smoke(tmp_path: Path) -> None:
    """真实 Web 入口：预检通过、模块级页面注册完成并到达 ui.run。"""
    stubs = _write_stubs(tmp_path)
    result = _run_entry("src.main_web", stubs)

    output = result.stdout + result.stderr
    assert result.returncode == 0, output
    assert "启动前检查（网页）：第三方依赖通过" in result.stdout
    assert "STUB_NICEGUI_RUN" in result.stdout
    assert "Traceback" not in output
