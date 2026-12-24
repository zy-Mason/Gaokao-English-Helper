# Copyright (C) 2026 Mason 朱懿
"""公开接口契约：每个模块用 __all__ 声明公开名称，下划线名称只在文件内部使用。

校验对象是 src 下所有模块（含入口与 dev 脚本）：
1. 必须声明字面量 __all__，无重复、无下划线名称、无幽灵名称；
2. 模块自身定义的全部公开函数、类、常量都必须列入 __all__；
3. 模块之间 import 只能取目标 __all__ 中的公开名称，禁止私有名称与星号导入。
"""
import ast
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[3]
SRC = ROOT / "src"

pytestmark = pytest.mark.integration


def _iter_modules(src: Path = SRC) -> list[tuple[Path, str, bool]]:
    """返回 (文件路径, 模块全名, 是否包 __init__)。"""
    root = src.parent
    found: list[tuple[Path, str, bool]] = []
    for path in sorted(src.rglob("*.py")):
        if "__pycache__" in path.parts:
            continue
        rel = path.relative_to(root).with_suffix("")
        parts = list(rel.parts)
        is_package = parts[-1] == "__init__"
        if is_package:
            parts = parts[:-1]
        found.append((path, ".".join(parts), is_package))
    return found


def _is_private(name: str) -> bool:
    """单下划线开头即私有；__dunder__ 属于 Python 协议名，不算私有实现。"""
    return name.startswith("_") and not (name.startswith("__") and name.endswith("__"))


def _target_names(target: ast.AST) -> list[str]:
    if isinstance(target, ast.Name):
        return [target.id]
    if isinstance(target, (ast.Tuple, ast.List)):
        names: list[str] = []
        for element in target.elts:
            names.extend(_target_names(element))
        return names
    return []


def _parse_all(tree: ast.Module) -> tuple[list[str] | None, str]:
    """读取 __all__ 字面量；缺失、非字面量或元素不是字符串时返回原因。"""
    value_node: ast.AST | None = None
    for node in tree.body:
        if (isinstance(node, ast.Assign)
                and any(isinstance(target, ast.Name) and target.id == "__all__"
                        for target in node.targets)):
            value_node = node.value
        elif (isinstance(node, ast.AnnAssign)
              and isinstance(node.target, ast.Name)
              and node.target.id == "__all__"):
            value_node = node.value
    if value_node is None:
        return None, "缺少 __all__"
    try:
        value = ast.literal_eval(value_node)
    except (ValueError, TypeError):
        return None, "__all__ 必须是字符串字面量列表"
    if not isinstance(value, (list, tuple)) or not all(
            isinstance(item, str) for item in value):
        return None, "__all__ 必须是字符串字面量列表"
    return list(value), ""


def _public_definitions(tree: ast.Module) -> set[str]:
    """模块自身定义的公开名称：函数、类与模块级变量/常量（忽略 import 与私有名）。"""
    names: set[str] = set()
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            if not _is_private(node.name):
                names.add(node.name)
        elif isinstance(node, ast.Assign):
            for target in node.targets:
                for name in _target_names(target):
                    if name != "__all__" and not _is_private(name):
                        names.add(name)
        elif isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name):
            name = node.target.id
            if name != "__all__" and not _is_private(name):
                names.add(name)
    return names


def _bound_names(tree: ast.Module) -> set[str]:
    """模块顶层可被 __all__ 引用的名称：自身定义加 import 绑定名。"""
    names = _public_definitions(tree)
    for node in tree.body:
        if isinstance(node, ast.FunctionDef) or isinstance(node, ast.AsyncFunctionDef):
            names.add(node.name)
        elif isinstance(node, ast.ClassDef):
            names.add(node.name)
        elif isinstance(node, (ast.Assign, ast.AnnAssign)):
            targets = node.targets if isinstance(node, ast.Assign) else [node.target]
            for target in targets:
                names.update(_target_names(target))
        elif isinstance(node, ast.Import):
            for alias in node.names:
                names.add(alias.asname or alias.name.split(".")[0])
        elif isinstance(node, ast.ImportFrom):
            for alias in node.names:
                if alias.name != "*":
                    names.add(alias.asname or alias.name)
    names.discard("__all__")
    return names


def _resolve_import(module: str, is_package: bool, level: int,
                    imported: str | None) -> str:
    """把相对导入还原成绝对模块名，与项目内模块名口径一致（含 src 前缀）。"""
    if level == 0:
        return imported or ""
    parts = module.split(".")
    strip = level - 1 if is_package else level
    base = parts[:len(parts) - strip] if strip <= len(parts) else []
    if imported:
        base.append(imported)
    return ".".join(base)


def _all_declaration_violations(src: Path) -> list[str]:
    """扫描指定 src 目录，返回 __all__ 声明违规；空列表表示通过。"""
    violations: list[str] = []
    modules = _iter_modules(src)
    if not modules:
        return ["没有扫描到任何源码模块"]
    root = src.parent
    for path, _, _ in modules:
        rel = path.relative_to(root)
        tree = ast.parse(path.read_text(encoding="utf-8"))
        all_names, error = _parse_all(tree)
        if all_names is None:
            violations.append(f"{rel}：{error}")
            continue
        duplicates = sorted({name for name in all_names if all_names.count(name) > 1})
        if duplicates:
            violations.append(f"{rel}：__all__ 存在重复名称：{'、'.join(duplicates)}")
        private_names = sorted(name for name in all_names if _is_private(name))
        if private_names:
            violations.append(
                f"{rel}：__all__ 不得暴露下划线名称：{'、'.join(private_names)}")
        public = _public_definitions(tree)
        missing = sorted(public - set(all_names))
        if missing:
            violations.append(f"{rel}：公开定义未列入 __all__：{'、'.join(missing)}")
        bound = _bound_names(tree)
        ghosts = sorted(set(all_names) - bound)
        if ghosts:
            violations.append(f"{rel}：__all__ 包含不存在的名称：{'、'.join(ghosts)}")
    return violations


def _private_import_violations(src: Path) -> list[str]:
    """扫描指定 src 目录，返回跨模块导入未公开名称的违规。"""
    modules = _iter_modules(src)
    exported: dict[str, set[str]] = {}
    for path, module, _ in modules:
        tree = ast.parse(path.read_text(encoding="utf-8"))
        all_names, _ = _parse_all(tree)
        exported[module] = set(all_names or [])

    root = src.parent
    violations: list[str] = []
    for path, module, is_package in modules:
        rel = path.relative_to(root)
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            if isinstance(node, ast.ImportFrom):
                if node.module == "__future__":
                    continue
                target = _resolve_import(module, is_package, node.level or 0, node.module)
                if target not in exported:
                    if node.level:
                        violations.append(
                            f"{rel}:{node.lineno}：无法解析内部导入目标 {target}")
                    continue
                if any(_is_private(part) for part in target.split(".")[1:]):
                    violations.append(
                        f"{rel}:{node.lineno}：不得导入私有模块 {target}")
                for alias in node.names:
                    if alias.name == "*":
                        violations.append(
                            f"{rel}:{node.lineno}：禁止星号导入 {target}，请显式导入 __all__ 中的名称")
                    elif _is_private(alias.name):
                        violations.append(
                            f"{rel}:{node.lineno}：不得导入 {target} 的私有名称 {alias.name}")
                    elif alias.name not in exported[target]:
                        violations.append(
                            f"{rel}:{node.lineno}：{target} 未在 __all__ 暴露 {alias.name}")
            elif isinstance(node, ast.Import):
                for alias in node.names:
                    for part in alias.name.split(".")[1:]:
                        if _is_private(part):
                            violations.append(
                                f"{rel}:{node.lineno}：不得导入私有模块 {alias.name}")
    return violations


def test_every_module_declares_complete_all() -> None:
    """每个模块必须有 __all__，且与自身公开定义完全一致。"""
    violations = _all_declaration_violations(SRC)
    assert violations == [], "模块公开接口声明违规：\n" + "\n".join(violations)


def test_private_names_are_not_imported_across_modules() -> None:
    """模块间只能导入目标 __all__ 暴露的公开名称，私有名称与星号导入均违规。"""
    violations = _private_import_violations(SRC)
    assert violations == [], "跨模块导入了未公开名称：\n" + "\n".join(violations)


def test_public_api_gate_detects_violations(tmp_path: Path) -> None:
    """负向对照：临时构造缺 __all__ 与导入私有名称的模块，确认门禁能抓出来。"""
    src = tmp_path / "src"
    core = src / "core"
    core.mkdir(parents=True)
    (core / "other.py").write_text(
        "__all__ = ['visible']\nvisible = 1\n_secret = 2\n", encoding="utf-8")
    (core / "bad.py").write_text(
        "from .other import _secret\n\ndef run():\n    return _secret\n",
        encoding="utf-8")

    declaration = _all_declaration_violations(src)
    imports = _private_import_violations(src)
    assert any("缺少 __all__" in item for item in declaration)
    assert any("私有名称 _secret" in item for item in imports)
