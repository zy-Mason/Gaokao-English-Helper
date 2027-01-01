# Copyright (C) 2026 Mason 朱懿
"""依赖方向：只允许自下而上单向依赖，flows 横向依赖必须在白名单内。"""
import ast
from pathlib import Path

import pytest

SRC = Path(__file__).resolve().parents[3] / "src"

pytestmark = pytest.mark.integration

# 分层：数字越小越底层；llm 零内部依赖，与 infra 同属最底层的适配器
LAYERS = {"infra": 0, "llm": 0, "core": 1, "flows": 2, "main_cli": 3,
          "main_headless": 3}
# 参与分层检查的内部包；其余首段视为标准库/第三方
INTERNAL_PACKAGES = {"infra", "core", "llm", "flows"}
# flows 层允许的同层横向依赖（其余横向依赖视为违规）
FLOWS_WHITELIST = {
    ("flows.story", "flows.rank"),        # 写故事前自动补打分
    ("flows.story", "flows.dictation"),   # 复用加粗正则扫描故事里的加粗词汇
    ("flows.story", "flows.json_retry"),  # 词汇清单 JSON 校验与追问重发
    ("flows.rank", "flows.json_retry"),   # 共用 JSON 容错
    ("flows.ocr", "flows.json_retry"),
    ("flows.dictation", "flows.json_retry"),
    ("flows.writing_picker", "flows.json_retry"),
    ("flows.headless", "flows.source_import"),  # headless 任务编排调度统一素材导入
    ("flows.headless", "flows.rank"),
    ("flows.headless", "flows.story"),
    ("flows.headless", "flows.dictation"),
    ("flows.headless", "flows.writing_picker"),
    ("flows.source_import", "flows.ocr"),          # 统一导入复用图片识别链
    ("flows.source_import", "flows.text_import"),  # 统一导入分派文本整理链
    ("flows.text_import", "flows.ocr"),            # 文本块复用 aijsoner 转词条
}


def _resolve_module(current: str, level: int, module: str | None) -> str:
    """把相对导入还原成绝对模块名。"""
    if level == 0:
        return module or ""
    parts = current.split(".")[:-level]
    if module:
        parts.extend(module.split("."))
    return ".".join(parts)


def _iter_modules(src: Path = SRC) -> list[tuple[Path, str]]:
    """遍历 src 下所有业务模块，排除人工调试目录。"""
    found: list[tuple[Path, str]] = []
    for path in sorted(src.rglob("*.py")):
        rel = path.relative_to(src)
        if rel.parts[0] in {"dev", "__pycache__"}:
            continue
        parts = rel.with_suffix("").parts
        if parts[-1] == "__init__":
            parts = parts[:-1]
        found.append((path, ".".join(parts)))
    return found


def _iter_imports(path: Path, module: str) -> list[str]:
    """返回该文件所有内部依赖的绝对模块名（外部库忽略）。"""
    tree = ast.parse(path.read_text(encoding="utf-8"))
    targets: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom):
            targets.append(_resolve_module(module, node.level or 0, node.module))
        elif isinstance(node, ast.Import):
            targets.extend(alias.name for alias in node.names)
    return targets


def _layer_violations(src: Path) -> list[str]:
    """扫描指定 src 目录，返回所有分层违规；空列表表示通过。"""
    violations: list[str] = []
    checked = 0
    for path, module in _iter_modules(src):
        source_layer = LAYERS.get(module.split(".")[0])
        if source_layer is None:
            continue
        for target in _iter_imports(path, module):
            target_pkg = target.split(".")[0]
            if target_pkg not in INTERNAL_PACKAGES:
                continue  # 标准库或第三方，不参与分层
            target_layer = LAYERS[target_pkg]
            checked += 1
            if target_layer > source_layer:
                violations.append(
                    f"{module} → {target}（反向：第 {source_layer} 层依赖第 {target_layer} 层）")
            elif (source_layer == target_layer == LAYERS["flows"]
                  and module != target and (module, target) not in FLOWS_WHITELIST):
                violations.append(f"{module} → {target}（flows 横向依赖未列入白名单）")
    if checked == 0:
        violations.append("没有扫描到任何分层依赖，检查扫描路径")
    return violations


def test_dependency_direction_is_one_way():
    violations = _layer_violations(SRC)
    assert violations == [], "依赖方向违规：\n" + "\n".join(violations)


def test_layer_gate_detects_violations(tmp_path: Path) -> None:
    """负向对照：临时构造反向依赖与未登记的 flows 横向依赖，确认门禁能抓出来。"""
    src = tmp_path / "src"
    (src / "core").mkdir(parents=True)
    (src / "flows").mkdir()
    (src / "core" / "bad.py").write_text(
        "from ..flows.rank import score_items\n", encoding="utf-8")
    (src / "flows" / "rank.py").write_text(
        "__all__ = ['score_items']\nscore_items = 1\n", encoding="utf-8")
    (src / "flows" / "a.py").write_text(
        "from .b import thing\n", encoding="utf-8")
    (src / "flows" / "b.py").write_text(
        "__all__ = ['thing']\nthing = 1\n", encoding="utf-8")

    violations = _layer_violations(src)
    assert any("反向" in item for item in violations)
    assert any("横向依赖未列入白名单" in item for item in violations)
