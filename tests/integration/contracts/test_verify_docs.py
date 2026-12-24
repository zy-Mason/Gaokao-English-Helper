# Copyright (C) 2026 Mason 朱懿
"""文档与代码对齐契约：包级 README、模块职责、文档导航与引用真实性。

校验对象是 `docs/` 下全部 Markdown（含 `docs/decision/`）、`src/` 下所有 README.md、
根目录 `README.md`、`AGENTS.md`、`tests/README.md` 与 `tests/VERIFY.md`：
1. `src` 根与它的每个一级子目录都必须有 README.md；
2. 每个模块都要有非空的模块 docstring（职责一句话）；
3. 每个模块都必须在所属包的 README 里被提到（按文件名出现即可）；
4. `docs/` 顶层文档登记在 docs/README.md 的导航表里，`docs/decision/` 文档登记在 docs/decision/README.md 的索引里；
5. 文档里的相对链接（含 `#锚点`）都能打开；
6. 反引号里引用的路径、模块名、公开名称都真实存在。
"""
from __future__ import annotations

import ast
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[3]
SRC = ROOT / "src"
DOCS = ROOT / "docs"

pytestmark = pytest.mark.integration

LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
CODE_RE = re.compile(r"`([^`\n]+)`")
FENCE_RE = re.compile(r"^\s*```")
INTERNAL_PACKAGES = {"infra", "core", "llm", "flows", "dev"}
ROOT_PREFIXES = ("src/", "tests/", "docs/")
PKG_PREFIX_RE = re.compile(r"^(infra|core|llm|flows|dev)/")
DOTTED_RE = re.compile(r"^(?:src\.)?([A-Za-z_][A-Za-z0-9_]*(?:\.[A-Za-z_][A-Za-z0-9_]*)+)$")
BARE_PY_RE = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*\.py$")
MEDIA_PREFIXES = ("http://", "https://", "mailto:")


def _readme_files(src: Path = SRC) -> list[Path]:
    return sorted(src.rglob("README.md"))


def _markdown_files(root: Path = ROOT, docs: Path = DOCS,
                    src: Path = SRC) -> list[Path]:
    found = list(docs.rglob("*.md")) + _readme_files(src)
    for path in (root / "README.md", root / "tests" / "README.md",
                 root / "tests" / "VERIFY.md", root / "AGENTS.md"):
        if path.is_file():
            found.append(path)
    return sorted(set(found))


def _package_dirs(src: Path = SRC) -> list[Path]:
    dirs = [src]
    for path in sorted(src.iterdir()):
        if path.is_dir() and path.name not in {"__pycache__"} and not path.name.startswith("."):
            dirs.append(path)
    return dirs


def _modules(src: Path = SRC) -> list[Path]:
    return [p for p in sorted(src.rglob("*.py")) if "__pycache__" not in p.parts]


def _text_lines_outside_fences(path: Path) -> list[tuple[int, str]]:
    """返回 (行号, 行内容)，跳过代码围栏内的行（那是示例代码，不是文档引用）。"""
    lines: list[tuple[int, str]] = []
    in_fence = False
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if FENCE_RE.match(line):
            in_fence = not in_fence
            continue
        if not in_fence:
            lines.append((number, line))
    return lines


def _slug(heading: str) -> str:
    """按 GitHub 规则生成标题锚点：小写、去标点、空格转连字符。"""
    text = heading.strip().lower()
    kept = "".join(ch for ch in text if ch.isalnum() or ch in " -_")
    return kept.replace(" ", "-")


def _anchors(path: Path) -> set[str]:
    found: set[str] = set()
    for _, line in _text_lines_outside_fences(path):
        match = re.match(r"^#{1,6}\s+(.*)$", line)
        if match:
            found.add(_slug(match.group(1)))
    return found


def _strip_anchor(target: str) -> tuple[str, str]:
    if "#" in target:
        path_part, anchor = target.split("#", 1)
        return path_part, anchor
    return target, ""


def _top_level_names(path: Path) -> set[str]:
    """模块顶层可引用的名称：自身定义 + import 绑定名（与 test_public_api 口径一致）。"""
    tree = ast.parse(path.read_text(encoding="utf-8"))
    names: set[str] = set()
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            names.add(node.name)
        elif isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name):
                    names.add(target.id)
                elif isinstance(target, (ast.Tuple, ast.List)):
                    names.update(
                        element.id for element in target.elts
                        if isinstance(element, ast.Name))
        elif isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name):
            names.add(node.target.id)
        elif isinstance(node, ast.Import):
            names.update(alias.asname or alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom):
            names.update(alias.asname or alias.name for alias in node.names
                         if alias.name != "*")
    return names


def _module_path(module: str, src: Path = SRC) -> Path | None:
    """把 `infra.paths` 这类模块名还原成文件路径；包也算存在。"""
    relative = Path(*module.split("."))
    file_path = src / relative.with_suffix(".py")
    if file_path.is_file():
        return file_path
    dir_path = src / relative
    if dir_path.is_dir():
        return dir_path
    return None


def _check_path_ref(token: str, root: Path = ROOT, src: Path = SRC) -> str | None:
    if token.startswith(ROOT_PREFIXES):
        candidate = root / token
    elif PKG_PREFIX_RE.match(token):
        candidate = src / token
    elif BARE_PY_RE.match(token):
        hit = next((p for p in root.rglob(token)
                    if ".git" not in p.parts and "__pycache__" not in p.parts), None)
        return None if hit else f"路径引用不存在：{token}"
    else:
        return None
    return None if candidate.exists() else f"路径引用不存在：{token}"


def _check_dotted_ref(token: str, root: Path = ROOT, src: Path = SRC) -> str | None:
    if token.rsplit(".", 1)[-1] in {"py", "md", "txt", "ini", "json", "jpg", "toml"}:
        return None  # 文件名（paths.py / README.md）由路径校验负责
    match = DOTTED_RE.match(token)
    if not match:
        return None
    parts = token.removeprefix("src.").split(".")
    if parts[0] not in INTERNAL_PACKAGES and parts[0] not in {"main_cli", "main_web"}:
        # 可能是裸模块名（如 samples.SAMPLE_OCR_TEXT），只在名字唯一时校验
        hits = [p for p in _modules(src) if p.stem == parts[0]]
        if len(hits) != 1:
            return None
        module_file = hits[0]
        attr = ".".join(parts[1:])
    else:
        # 从长到短找最长可解析模块前缀，剩下的是属性路径
        module_file = None
        attr_parts: list[str] = []
        for index in range(len(parts), 0, -1):
            candidate = _module_path(".".join(parts[:index]), src)
            if candidate is not None:
                module_file = candidate
                attr_parts = parts[index:]
                break
        if module_file is None:
            return f"模块引用不存在：{token}"
        attr = ".".join(attr_parts)
    if not attr:
        return None
    head = attr.split(".")[0]
    if module_file.is_dir():
        # 包本身只有 __init__.py 可引用
        module_file = module_file / "__init__.py"
    if head not in _top_level_names(module_file):
        return f"名称不存在：{token}（{module_file.relative_to(root)} 未定义 {head}）"
    return None


def _missing_readmes(src: Path, root: Path) -> list[str]:
    return [str(d.relative_to(root)) for d in _package_dirs(src)
            if not (d / "README.md").is_file()]


def _missing_docstrings(src: Path, root: Path) -> list[str]:
    missing: list[str] = []
    for path in _modules(src):
        tree = ast.parse(path.read_text(encoding="utf-8"))
        docstring = ast.get_docstring(tree)
        if not docstring or not docstring.strip():
            missing.append(str(path.relative_to(root)))
    return missing


def _link_violations(paths: list[Path], root: Path) -> list[str]:
    violations: list[str] = []
    for path in paths:
        for number, line in _text_lines_outside_fences(path):
            for match in LINK_RE.finditer(line):
                target = match.group(1).strip()
                if target.startswith(MEDIA_PREFIXES) or "<" in target:
                    continue
                path_part, anchor = _strip_anchor(target)
                destination = (path.parent / path_part).resolve() if path_part else path
                if not destination.exists():
                    violations.append(
                        f"{path.relative_to(root)}:{number}：链接目标不存在 {target}")
                    continue
                if anchor and destination.is_file() and destination.suffix == ".md":
                    if anchor not in _anchors(destination):
                        violations.append(
                            f"{path.relative_to(root)}:{number}：锚点不存在 {target}")
    return violations


def _backtick_violations(paths: list[Path], root: Path, src: Path) -> list[str]:
    violations: list[str] = []
    for path in paths:
        for number, line in _text_lines_outside_fences(path):
            for match in CODE_RE.finditer(line):
                token = match.group(1).strip()
                if not token or any(ch in token for ch in "<>*"):
                    continue
                # 带括号的调用写成 `infra.config.create_template(...)`，只校验名称部分
                head = token.split("(", 1)[0].rstrip("()")
                if not head:
                    continue
                problem = _check_path_ref(head, root, src) or _check_dotted_ref(head, root, src)
                if problem:
                    violations.append(f"{path.relative_to(root)}:{number}：{problem}")
    return violations


def test_every_package_has_readme() -> None:
    """src 根与每个一级子目录都要有 README.md。"""
    missing = _missing_readmes(SRC, ROOT)
    assert _package_dirs(SRC), "没有扫描到任何包目录"
    assert missing == [], "以下目录缺少 README.md：\n" + "\n".join(missing)


def test_every_module_has_docstring() -> None:
    """每个模块都要有非空 docstring，用一句话说明职责。"""
    missing = _missing_docstrings(SRC, ROOT)
    assert _modules(SRC), "没有扫描到任何源码模块"
    assert missing == [], "以下模块缺少模块 docstring：\n" + "\n".join(missing)


def test_every_module_listed_in_package_readme() -> None:
    """每个模块都要在所属包的 README 里被提到（按文件名出现即可）。"""
    violations: list[str] = []
    modules = _modules(SRC)
    assert modules, "没有扫描到任何源码模块"
    for path in modules:
        if path.name == "__init__.py":
            continue  # 包的 __init__ 由“每包有 README”覆盖，不要求单独罗列
        readme = path.parent / "README.md"
        if not readme.is_file():
            violations.append(f"{path.relative_to(ROOT)}：所属目录没有 README.md")
            continue
        if path.name not in readme.read_text(encoding="utf-8"):
            violations.append(
                f"{path.relative_to(ROOT)}：未在 {readme.relative_to(ROOT)} 中出现")
    assert violations == [], "模块未登记到所属包 README：\n" + "\n".join(violations)


def test_docs_index_lists_every_document() -> None:
    """docs/ 顶层文档登记在 docs/README.md；decision 文档登记在 decision/README.md。"""
    index = (DOCS / "README.md").read_text(encoding="utf-8")
    missing = [path.name for path in sorted(DOCS.glob("*.md"))
               if path.name != "README.md" and f"({path.name}" not in index]
    decision = DOCS / "decision"
    decision_index = decision / "README.md"
    if decision_index.is_file():
        if "(decision/README.md" not in index:
            missing.append("decision/README.md")
        decision_text = decision_index.read_text(encoding="utf-8")
        for path in sorted(decision.glob("*.md")):
            if path.name != "README.md" and f"({path.name}" not in decision_text:
                missing.append(f"decision/{path.name}")
    assert missing == [], "以下文档未登记在对应导航或索引：\n" + "\n".join(missing)


def test_relative_links_resolve() -> None:
    """文档里的相对链接（含锚点）必须能打开目标文件与标题。"""
    files = _markdown_files()
    assert files, "没有扫描到任何文档"
    violations = _link_violations(files, ROOT)
    assert violations == [], "文档链接失效：\n" + "\n".join(violations)


def test_backticked_references_exist() -> None:
    """反引号里的路径、模块名、公开名都要真实存在；写错的引用直接暴露。"""
    files = _markdown_files()
    assert files, "没有扫描到任何文档"
    violations = _backtick_violations(files, ROOT, SRC)
    assert violations == [], "文档引用了不存在的代码对象：\n" + "\n".join(violations)


def test_docs_gate_detects_violations(tmp_path: Path) -> None:
    """负向对照：临时构造缺 docstring 的模块、坏链接与错误反引号引用。"""
    src = tmp_path / "src"
    docs = tmp_path / "docs"
    (src / "infra").mkdir(parents=True)
    docs.mkdir()
    (src / "infra" / "__init__.py").write_text(
        '"""包初始化。"""\n__all__ = []\n', encoding="utf-8")
    (src / "infra" / "bad.py").write_text("value = 1\n", encoding="utf-8")
    bad_doc = docs / "bad.md"
    bad_doc.write_text(
        "# 标题\n\n[坏链接](missing.md)\n\n引用 `src/nope.py` 与 `infra.missing.name`。\n",
        encoding="utf-8",
    )

    assert _missing_docstrings(src, tmp_path) == ["src/infra/bad.py"]
    links = _link_violations([bad_doc], tmp_path)
    refs = _backtick_violations([bad_doc], tmp_path, src)
    assert any("链接目标不存在" in item for item in links)
    assert any("路径引用不存在" in item for item in refs)
    assert any("名称不存在" in item for item in refs)
