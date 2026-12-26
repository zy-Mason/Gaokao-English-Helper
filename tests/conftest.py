# Copyright (C) 2026 Mason 朱懿
"""pytest 全局夹具：注入缺失依赖的 stub、一次性导入业务模块，并隔离全局状态。

测试按隔离度分为 tests/unit（单模块、外部依赖隔离）、tests/integration
（跨模块协作、落盘链路与全仓库契约）与 tests/live（真实 API Key 与在线服务，
不进默认 testpaths，只能显式运行）；收集时强制校验目录与标记一致。
业务模块只在这里导入一次：pytest 加载本文件早于收集测试模块，因此
「导入全部模块后 pdfpecker 未被加载」这类断言的结果是确定的。测试文件
可以直接静态导入业务模块（拿到的是已缓存的模块对象）。
"""
from __future__ import annotations

import importlib
import logging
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
    """临时工作目录：建好 images/data/json/data/stories/data/logs/output/md/output/pdf 并设为全局工作目录，结束后还原。

    每个用到工作目录的用例各自申请，不再依赖别的用例留下的 with 块。
    """
    from src.infra import paths

    old = getattr(paths, "_WORKSPACE", "")
    (tmp_path / "images").mkdir()
    (tmp_path / "data").mkdir()
    (tmp_path / "data" / "json").mkdir()
    (tmp_path / "data" / "stories").mkdir()
    (tmp_path / "data" / "logs").mkdir()
    (tmp_path / "output" / "md").mkdir(parents=True)
    (tmp_path / "output" / "pdf").mkdir(parents=True)
    paths.set_workspace(str(tmp_path))
    yield str(tmp_path)
    paths._WORKSPACE = old


@pytest.fixture(autouse=True)
def _restore_prompts() -> Iterator[None]:
    """每个用例结束后把提示词与故事人名候选池恢复为内置值，避免覆盖残留串联。"""
    yield
    from src.llm.prompts import configure_prompts, configure_story_names

    configure_prompts({})
    configure_story_names(())


@pytest.fixture(autouse=True)
def _reset_logging() -> Iterator[None]:
    """每个用例结束后还原全局 logging 状态，避免处理器、级别与 Web 日志串到其他用例。

    这里必须直接复位模块内部的全局开关（_configured / _WEB_LOG_HANDLER 等），
    属于测试基础设施对私有状态的约定例外，见 tests/README.md。
    """
    yield
    from src import main_web
    from src.infra import log as log_mod

    log_mod.detach_file_handler()
    log_mod._configured = False
    base = logging.getLogger("src")
    for handler in list(base.handlers):
        base.removeHandler(handler)
        handler.close()
    base.setLevel(logging.NOTSET)
    base.propagate = True
    main_web._WEB_LOG_HANDLER = None
    with main_web._LOG_LOCK:
        main_web._LOG_LINES.clear()
    base.addHandler(logging.NullHandler())


REQUIRED_MARKERS = {"unit", "integration", "live"}


def _live_dir() -> Path:
    return (ROOT / "tests" / "live").resolve()


def _live_requested(config: pytest.Config) -> bool:
    """命令行是否显式指定了 tests/live 下的路径（目录或具体测试文件）。"""
    live = _live_dir()
    base = Path(config.invocation_params.dir)
    for arg in config.args:
        target = arg.split("::", 1)[0]
        if not target:
            continue
        path = Path(target)
        if not path.is_absolute():
            path = base / path
        try:
            resolved = path.resolve()
        except OSError:
            continue
        if resolved == live or live in resolved.parents:
            return True
    return False


def pytest_ignore_collect(collection_path: Path,
                          config: pytest.Config) -> bool:
    """未显式指定 tests/live 时跳过收集在线测试，避免 pytest tests 误触发真实调用。"""
    live = _live_dir()
    try:
        resolved = collection_path.resolve()
    except OSError:
        return False
    if resolved != live and live not in resolved.parents:
        return False
    return not _live_requested(config)


def pytest_collection_modifyitems(config: pytest.Config,
                                  items: list[pytest.Item]) -> None:
    """收集后校验：每个用例必须位于 unit/integration/live 目录，且只带对应分类标记。"""
    problems: list[str] = []
    for item in items:
        try:
            relative = item.path.relative_to(ROOT / "tests")
        except ValueError:
            relative = None
        first = relative.parts[0] if relative and relative.parts else None
        location = first if first in REQUIRED_MARKERS else None
        markers = {marker.name for marker in item.iter_markers()
                   if marker.name in REQUIRED_MARKERS}
        if location is None:
            problems.append(
                f"{item.nodeid}：不在 tests/unit、tests/integration 或 tests/live 下")
        elif markers != {location}:
            found = "、".join(sorted(markers)) or "无"
            problems.append(f"{item.nodeid}：应标 {location}，实际标记：{found}")
    if problems:
        raise pytest.UsageError(
            "测试目录与 unit/integration/live 标记不一致：\n" + "\n".join(problems))
