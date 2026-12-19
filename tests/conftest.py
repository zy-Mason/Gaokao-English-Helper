# Copyright (C) 2026 Mason 朱懿
"""pytest 全局夹具：注入缺失依赖的 stub、一次性导入业务模块，并隔离全局状态。

业务模块只在这里导入一次：pytest 加载本文件早于收集测试模块，因此
「导入全部模块后 pdfpecker 未被加载」这类断言的结果是确定的。测试文件
可以直接静态导入业务模块（拿到的是已缓存的模块对象）。
"""
from __future__ import annotations

import importlib
import sys
import types
from collections.abc import Iterator
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

PACKAGES = ["infra", "core", "llm", "flows"]
ENTRIES = ["src.main_cli", "src.main_web"]


def _install_stubs() -> None:
    """第三方依赖缺失时注入 stub，避免导入链验证被环境阻塞。

    pdfpecker 不注入：它已改为在 md_to_pdf 内懒加载，导入全模块时不应触发；
    一旦有人把 import 挪回顶层，这里会直接 ImportError，正是想要的效果。
    """
    try:
        import openai  # noqa: F401
    except ModuleNotFoundError:
        openai_mod = types.ModuleType("openai")

        class _AsyncOpenAI:
            def __init__(self, *args: object, **kwargs: object) -> None:
                pass

        openai_mod.AsyncOpenAI = _AsyncOpenAI  # type: ignore[attr-defined]
        sys.modules["openai"] = openai_mod

        types_mod = types.ModuleType("openai.types")
        chat_mod = types.ModuleType("openai.types.chat")

        class ChatCompletionMessage:
            pass

        chat_mod.ChatCompletionMessage = ChatCompletionMessage  # type: ignore[attr-defined]
        types_mod.chat = chat_mod  # type: ignore[attr-defined]
        sys.modules["openai.types"] = types_mod
        sys.modules["openai.types.chat"] = chat_mod

    try:
        import nicegui  # noqa: F401
    except ModuleNotFoundError:
        # 只要求能让 main_web 导入成功：任何 ui.xxx 都当作可调用的占位组件
        class _Stub:
            def __call__(self, *args: object, **kwargs: object) -> object:
                return lambda func: func

        class _StubUI:
            def __getattr__(self, name: str) -> _Stub:
                return _Stub()

        nicegui_mod = types.ModuleType("nicegui")
        nicegui_mod.ui = _StubUI()  # type: ignore[attr-defined]
        sys.modules["nicegui"] = nicegui_mod


def _import_all() -> dict[str, types.ModuleType]:
    """导入四个业务包下所有模块与两个入口，返回 {短名: 模块对象}。"""
    loaded: dict[str, types.ModuleType] = {}
    for package in PACKAGES:
        package_dir = ROOT / "src" / package
        for path in sorted(package_dir.glob("*.py")):
            if path.stem == "__init__":
                continue
            loaded[path.stem] = importlib.import_module(f"src.{package}.{path.stem}")
    for name in ENTRIES:
        importlib.import_module(name)
    return loaded


_install_stubs()
MODULES = _import_all()


@pytest.fixture(scope="session")
def modules() -> dict[str, types.ModuleType]:
    """已导入的业务模块集合；请求它即表示「全部模块导入完成」。"""
    return MODULES


@pytest.fixture
def workspace(tmp_path: Path) -> Iterator[str]:
    """临时工作目录：建好 images/data/output 并设为全局工作目录，结束后还原。

    每个用到工作目录的用例各自申请，不再依赖别的用例留下的 with 块。
    """
    from src.infra import paths

    old = getattr(paths, "_WORKSPACE", "")
    (tmp_path / "images").mkdir()
    (tmp_path / "data").mkdir()
    (tmp_path / "output").mkdir()
    paths.set_workspace(str(tmp_path))
    yield str(tmp_path)
    paths._WORKSPACE = old


@pytest.fixture(autouse=True)
def _restore_prompts() -> Iterator[None]:
    """每个用例结束后把提示词恢复为内置文本，避免覆盖残留串联到下一个用例。"""
    yield
    from src.llm.prompts import configure_prompts

    configure_prompts({})
