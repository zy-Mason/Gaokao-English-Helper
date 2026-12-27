# Copyright (C) 2026 Mason 朱懿
"""函数 docstring 契约：src 下全部函数用中文 Google 风格注明参数与返回值含义。

扫描 `src/**/*.py` 的所有函数定义（含私有函数、类方法、异步函数与嵌套函数），
要求 docstring 首行一句话职责，有非 self/cls 参数时列 `Args:` 段并逐参数说明含义，
所有函数列 `Returns:` 段并说明返回值含义；不重复写括号类型。
"""
from __future__ import annotations

import ast
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[3]
SRC = ROOT / "src"

pytestmark = pytest.mark.integration

_CN_RE = re.compile(r"[\u4e00-\u9fff]")
_ARGS_HEAD = "Args:"
_RETURNS_HEAD = "Returns:"
_SECTION_HEADS = {
    "Args:", "Arguments:", "Parameters:", "Returns:", "Return:",
    "Yields:", "Raises:", "Examples:", "Example:", "Note:", "Notes:",
}
_ARG_ENTRY_RE = re.compile(r"^\s*\*{0,2}(\w+)\s*(?:\(([^)]*)\)\s*)?:\s*(.*)$")
_TYPED_ARG_RE = re.compile(r"^\s*\*{0,2}\w+\s*\([^)]*\)\s*:")


def _modules(src: Path) -> list[Path]:
    """返回 src 下参与扫描的 Python 文件，跳过缓存目录。"""
    return [p for p in sorted(src.rglob("*.py")) if "__pycache__" not in p.parts]


def _functions(tree: ast.Module) -> list[tuple[ast.FunctionDef | ast.AsyncFunctionDef, str]]:
    """返回模块内全部函数定义及其带类名的限定名，含嵌套函数。"""
    found: list[tuple[ast.FunctionDef | ast.AsyncFunctionDef, str]] = []

    def walk(node: ast.AST, prefix: str) -> None:
        for child in ast.iter_child_nodes(node):
            if isinstance(child, (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
                qualname = f"{prefix}.{child.name}" if prefix else child.name
                if isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    found.append((child, qualname))
                    walk(child, qualname)
                else:
                    walk(child, qualname)
            else:
                walk(child, prefix)

    walk(tree, "")
    return found


def _param_names(node: ast.FunctionDef | ast.AsyncFunctionDef) -> list[str]:
    """返回需要说明的参数名，排除 self/cls 并保留 vararg/kwarg 的原始名字。"""
    args = node.args
    names = [a.arg for a in args.posonlyargs + args.args + args.kwonlyargs]
    if args.vararg is not None:
        names.append(args.vararg.arg)
    if args.kwarg is not None:
        names.append(args.kwarg.arg)
    return [name for name in names if name not in {"self", "cls"}]


def _section_lines(docstring: str, head: str) -> list[str]:
    """提取 Google 风格指定段（如 Args/Returns）下的缩进行。"""
    lines = docstring.splitlines()
    body: list[str] = []
    in_section = False
    for line in lines:
        stripped = line.strip()
        if stripped in _SECTION_HEADS:
            in_section = stripped == head
            continue
        if stripped and not line.startswith((" ", "\t")):
            in_section = False
            continue
        if in_section and stripped:
            body.append(line)
    return body


def _docstring_violations(node: ast.FunctionDef | ast.AsyncFunctionDef,
                          qualname: str) -> list[str]:
    """检查单个函数的 docstring，返回违规说明列表。"""
    docstring = ast.get_docstring(node)
    if not docstring or not docstring.strip():
        return [f"{qualname}：缺少 docstring"]
    problems: list[str] = []
    content = docstring.strip().splitlines()
    if not content[0].strip():
        problems.append("docstring 首行缺少一句话职责")
    lines = docstring.splitlines()
    if _ARGS_HEAD not in {line.strip() for line in lines}:
        if _param_names(node):
            problems.append("缺少 Args: 段")
    else:
        entries: dict[str, str] = {}
        for line in _section_lines(docstring, _ARGS_HEAD):
            if _TYPED_ARG_RE.match(line):
                problems.append("Args 中不要重复写括号类型")
            match = _ARG_ENTRY_RE.match(line)
            if match:
                entries[match.group(1)] = match.group(3).strip()
        for name in _param_names(node):
            if name not in entries:
                problems.append(f"Args 缺少参数 {name}")
            elif not _CN_RE.search(entries[name]):
                problems.append(f"Args 参数 {name} 缺少中文含义说明")
    if _RETURNS_HEAD not in {line.strip() for line in lines}:
        problems.append("缺少 Returns: 段")
    else:
        text = "\n".join(_section_lines(docstring, _RETURNS_HEAD))
        if not _CN_RE.search(text):
            problems.append("Returns 缺少中文含义说明")
    return [f"{qualname}：{problem}" for problem in problems]


def _scan(src: Path, root: Path) -> list[str]:
    """扫描 src 下全部函数，返回带文件与行号的违规清单。"""
    violations: list[str] = []
    for path in _modules(src):
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for node, qualname in _functions(tree):
            for problem in _docstring_violations(node, qualname):
                violations.append(
                    f"{path.relative_to(root)}:{node.lineno} {problem}")
    return violations


def test_every_function_documents_args_and_returns() -> None:
    """src 下所有函数都要用中文 Google 风格注明参数与返回值含义。"""
    assert _modules(SRC), "没有扫描到任何源码模块"
    violations = _scan(SRC, ROOT)
    assert violations == [], "函数 docstring 不符合 C4.4：\n" + "\n".join(violations)


def test_docstring_gate_detects_violations(tmp_path: Path) -> None:
    """负向对照：临时构造缺段、漏参数、只写类型与括号类型的违规并断言能被抓出。"""
    src = tmp_path / "src"
    (src / "infra").mkdir(parents=True)
    (src / "infra" / "bad.py").write_text(
        '"""示例模块。"""\n'
        "def no_doc(x):\n"
        "    return x\n"
        "def no_args(x, y):\n"
        '    """一句话职责。\n\n'
        "    Returns:\n"
        "        结果。\n"
        '    """\n'
        "    return x + y\n"
        "def missing_param(x, y):\n"
        '    """一句话职责。\n\n'
        "    Args:\n"
        "        x: 第一个数。\n\n"
        "    Returns:\n"
        "        结果。\n"
        '    """\n'
        "    return x + y\n"
        "def no_returns(x):\n"
        '    """一句话职责。\n\n'
        "    Args:\n"
        "        x: 第一个数。\n"
        '    """\n'
        "    return x\n"
        "def typed_only(x):\n"
        '    """一句话职责。\n\n'
        "    Args:\n"
        "        x: str\n\n"
        "    Returns:\n"
        "        int\n"
        '    """\n'
        "    return 1\n"
        "def parenthesized_type(x):\n"
        '    """一句话职责。\n\n'
        "    Args:\n"
        "        x (str): 输入文本。\n\n"
        "    Returns:\n"
        "        输出文本。\n"
        '    """\n'
        "    return x\n",
        encoding="utf-8",
    )
    violations = _scan(src, tmp_path)
    joined = "\n".join(violations)
    assert any("no_doc" in item and "缺少 docstring" in item for item in violations)
    assert any("no_args" in item and "缺少 Args: 段" in item for item in violations)
    assert any("missing_param" in item and "Args 缺少参数 y" in item for item in violations)
    assert any("no_returns" in item and "缺少 Returns: 段" in item for item in violations)
    assert any("typed_only" in item and "缺少中文含义说明" in item for item in violations)
    assert "Args 中不要重复写括号类型" in joined
