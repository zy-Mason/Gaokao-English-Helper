# Copyright (C) 2026 Mason 朱懿
"""测试卫生契约：公开测试不碰 src 私有成员，且每个测试文件都登记在 tests/README.md。"""
import ast
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[3]
SRC = ROOT / "src"
TESTS_README = ROOT / "tests" / "README.md"
INTEGRATION_GROUPS = {"contracts", "flows", "app", "llm"}

pytestmark = pytest.mark.integration


def _test_files() -> list[Path]:
    found: list[Path] = []
    for folder in ("unit", "integration"):
        found.extend(sorted(path for path in (ROOT / "tests" / folder).rglob("test_*.py")
                            if "__pycache__" not in path.parts))
    return found


def _subdirs(folder: str) -> set[str]:
    """tests/<folder> 下的第一层子目录名（跳过 __pycache__ 这类字节码缓存）。"""
    return {path.name for path in (ROOT / "tests" / folder).iterdir()
            if path.is_dir() and not path.name.startswith("__")}


def _stray_tests(folder: str) -> list[str]:
    """直接放在 tests/<folder> 根下、没有归入子目录的测试文件。"""
    return sorted(path.name for path in (ROOT / "tests" / folder).glob("test_*.py"))


def _module_aliases(tree: ast.Module,
                    src: Path = SRC) -> tuple[dict[str, str], list[tuple[int, str]]]:
    """返回 {测试里的变量名: src 模块全名} 以及直接导入私有名称的违规。"""
    aliases: dict[str, str] = {}
    violations: list[tuple[int, str]] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom) and node.module:
            for alias in node.names:
                if alias.name == "*":
                    violations.append((node.lineno, f"星号导入 {node.module}"))
                    continue
                bound = alias.asname or alias.name
                if node.module.startswith("src.") and alias.name.startswith("_"):
                    violations.append((node.lineno, f"导入私有名称 {node.module}.{alias.name}"))
                base = src.joinpath(*node.module.split(".")[1:])
                candidate = base / alias.name
                is_module = ((candidate.is_dir()
                              and (candidate / "__init__.py").is_file())
                             or (base / f"{alias.name}.py").is_file())
                if is_module:
                    aliases[bound] = f"{node.module}.{alias.name}"
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.startswith("src."):
                    bound = alias.asname or alias.name.split(".")[0]
                    aliases[bound] = alias.name
    return aliases, violations


def _public_test_violations(path: Path, root: Path, src: Path) -> list[str]:
    """扫描一个公开测试文件，返回它接触 src 私有成员的违规列表。"""
    violations: list[str] = []
    tree = ast.parse(path.read_text(encoding="utf-8"))
    aliases, import_issues = _module_aliases(tree, src)
    rel = path.relative_to(root)
    for lineno, issue in import_issues:
        violations.append(f"{rel}:{lineno}：{issue}")
    for node in ast.walk(tree):
        if (isinstance(node, ast.Attribute)
                and isinstance(node.value, ast.Name)
                and node.value.id in aliases
                and node.attr.startswith("_")):
            violations.append(
                f"{rel}:{node.lineno}：访问私有成员 {aliases[node.value.id]}.{node.attr}")
        if not (isinstance(node, ast.Call)
                and isinstance(node.func, ast.Attribute)
                and node.func.attr == "setattr"
                and len(node.args) >= 2):
            continue
        target, name = node.args[0], node.args[1]
        if (isinstance(target, ast.Name) and target.id in aliases
                and isinstance(name, ast.Constant)
                and isinstance(name.value, str) and name.value.startswith("_")):
            violations.append(
                f"{rel}:{node.lineno}：对 {aliases[target.id]} 打桩私有成员 {name.value}")
        if (isinstance(target, ast.Constant) and isinstance(target.value, str)
                and target.value.startswith("src.")
                and any(part.startswith("_") for part in target.value.split("."))):
            violations.append(f"{rel}:{node.lineno}：按路径打桩私有成员 {target.value}")
    return violations


def test_public_tests_do_not_touch_private_src_members() -> None:
    violations: list[str] = []
    scanned = 0
    for path in _test_files():
        if path.name.endswith("_private.py"):
            continue
        scanned += 1
        violations.extend(_public_test_violations(path, ROOT, SRC))
    assert scanned >= 20, "没有扫描到足够的公开测试文件，检查扫描路径"
    assert violations == [], "公开测试引用了 src 私有成员（请移入 *_private.py）：\n" + "\n".join(violations)


def test_hygiene_gate_detects_private_access(tmp_path: Path) -> None:
    """负向对照：临时构造访问私有成员与导入私有名称的公开测试。"""
    src = tmp_path / "src"
    (src / "core").mkdir(parents=True)
    (src / "core" / "store.py").write_text("__all__ = []\n_secret = 1\n", encoding="utf-8")
    test_file = tmp_path / "tests" / "integration" / "app" / "test_bad.py"
    test_file.parent.mkdir(parents=True)
    test_file.write_text(
        "import src.core.store as store\n"
        "from src.core.store import _secret\n"
        "\n"
        "def test_bad():\n"
        "    assert store._secret is None and _secret is None\n",
        encoding="utf-8",
    )

    violations = _public_test_violations(test_file, tmp_path, src)
    assert any("导入私有名称" in item for item in violations)
    assert any("访问私有成员" in item for item in violations)


def test_every_test_file_is_listed_in_tests_readme() -> None:
    text = TESTS_README.read_text(encoding="utf-8")
    missing = [str(path.relative_to(ROOT)).replace("\\", "/")
               for path in _test_files() if str(path.relative_to(ROOT)).replace("\\", "/") not in text]
    assert missing == [], "以下测试文件未登记在 tests/README.md 清单里：\n" + "\n".join(missing)


def test_unit_dirs_mirror_src_packages() -> None:
    """tests/unit 下必须按 src 的五个包建子目录，且测试文件不能散在 unit 根下。"""
    packages = {path.name for path in SRC.iterdir()
                if path.is_dir() and (path / "__init__.py").is_file()}
    assert _subdirs("unit") == packages, (
        "tests/unit 的子目录必须与 src 的包一一对应：\n"
        f"实际：{sorted(_subdirs('unit'))}；应为：{sorted(packages)}")
    assert _stray_tests("unit") == [], "tests/unit 根下不能直接放测试文件"


def test_integration_dirs_grouped_by_kind() -> None:
    """tests/integration 下按契约、业务链路、入口装配、模型客户端分组。"""
    assert _subdirs("integration") == INTEGRATION_GROUPS, (
        f"tests/integration 的子目录只能是 {sorted(INTEGRATION_GROUPS)}，"
        f"实际：{sorted(_subdirs('integration'))}")
    assert _stray_tests("integration") == [], "tests/integration 根下不能直接放测试文件"
