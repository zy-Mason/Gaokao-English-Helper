# Copyright (C) 2026 Mason 朱懿
"""重构回归基线：可反复运行，验证导入链、纯函数行为与模块依赖方向。

用法（在仓库根目录）：
    python -m src.scripts.smoke                  # 检查行为，层级只报告不拦截
    python -m src.scripts.smoke --strict-layers   # 依赖方向违规直接判定失败

第三方依赖（openai / pdfpecker）未安装时自动注入最小 stub，因此本脚本
在未装依赖的机器上也能跑，用于验证导入链本身是否被污染。
"""
from __future__ import annotations

import ast
import asyncio
import importlib
import os
import sys
import tempfile
import types
from pathlib import Path

# 业务模块位于包 src 下；把仓库根放进 sys.path，脚本才能从任意目录按 src.* 导入
SRC = Path(__file__).resolve().parent.parent
ROOT = SRC.parent
sys.path.insert(0, str(ROOT))

# 阶段迁移时改这里即可：模块分散在 infra / core / llm / flows 四个包下
PACKAGES = ["infra", "core", "llm", "flows"]
# 入口脚本：位于包 src 下且文件名是合法模块名，可直接 import_module
ENTRIES = ["src.main_cli", "src.main_web"]

# 依赖分层：数字越小越底层，只能依赖同级或更低层。
# llm 零内部依赖，与 infra 同属最底层的适配器；core 居中，flows 与入口依次向上
LAYERS = {"infra": 0, "llm": 0, "core": 1, "flows": 2,
          "main_cli": 3, "main_web": 3}
# 项目内部包（含迁移期待删除的 tools）；其余首段视为标准库/第三方，不参与分层检查
INTERNAL_PACKAGES = {"infra", "core", "llm", "flows", "tools"}
# flows 层允许的同层横向依赖（其余横向依赖视为违规）
FLOWS_WHITELIST = {
    ("flows.story", "flows.rank"),        # 写故事前自动补打分
    ("flows.rank", "flows.json_retry"),   # 共用 JSON 容错
    ("flows.ocr", "flows.json_retry"),
    ("flows.dictation", "flows.json_retry"),
}

FAILED: list[str] = []


def install_stubs() -> None:
    """第三方依赖缺失时注入 stub，避免导入链验证被环境阻塞。

    pdfpecker 不注入：它已改为在 md_to_pdf 内懒加载，导入全模块时不应触发；
    一旦有人把 import 挪回顶层，这里会直接 ImportError，正是想要的效果。
    """
    try:
        import openai  # noqa: F401
    except ModuleNotFoundError:
        openai_mod = types.ModuleType("openai")

        class _AsyncOpenAI:
            def __init__(self, *a, **k) -> None:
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


def check(name: str, condition: bool, detail: str = "") -> None:
    if condition:
        print(f"  OK   {name}")
    else:
        print(f"  FAIL {name}{'  ' + detail if detail else ''}")
        FAILED.append(name)


def check_eq(name: str, actual: object, expected: object) -> None:
    check(name, actual == expected, f"期望 {expected!r}，实际 {actual!r}")


def import_entry(name: str) -> types.ModuleType:
    """导入入口模块：模块名与文件名一致，直接按模块名导入即可。"""
    return importlib.import_module(name)


def import_all() -> dict[str, types.ModuleType]:
    """导入所有模块与入口，返回 {模块名: 模块对象}。"""
    loaded: dict[str, types.ModuleType] = {}
    for package in PACKAGES:
        package_dir = SRC / package
        for path in sorted(package_dir.glob("*.py")):
            if path.stem == "__init__":
                continue
            loaded[path.stem] = importlib.import_module(f"src.{package}.{path.stem}")
    for name in ENTRIES:
        import_entry(name)
    return loaded


def check_pure(mods: dict[str, types.ModuleType]) -> None:
    """纯函数行为：无 IO、无网络，重构中最容易被静默改坏的部分。"""
    schema, render_mod = mods["schema"], mods["render"]
    dictation_mod = mods["dictation"]

    item = schema.new_item("apple", "苹果")
    check("new_item 初始未打分", item[schema.SCORE_KEY] is None)
    check("has_score 识别未打分", not schema.has_score(item))
    check("has_score 识别已打分", schema.has_score({**item, schema.SCORE_KEY: 8.0}))

    fenced = '```json\n{"items": [{"en": "a", "zh": "阿"}]}\n```'
    check_eq("loads_object 忽略代码围栏",
             schema.loads_object(fenced)[schema.ITEMS_KEY],
             [{"en": "a", "zh": "阿"}])
    try:
        schema.loads_object("这里没有 JSON")
        check("loads_object 无 JSON 时抛 ValueError", False)
    except ValueError:
        check("loads_object 无 JSON 时抛 ValueError", True)

    scored = {**schema.new_item("apple", "苹果"), schema.SCORE_KEY: 8.5}
    check_eq("render 拼接英文/中文/分数",
             render_mod.render({schema.ITEMS_KEY: [scored]}), "apple 苹果 8.5\n")

    blanked = dictation_mod.add_blanks("**Crowds jammed the entrance** to the door.")
    check("add_blanks 追加序号与横线", "1." in blanked and "__" in blanked, blanked[:60])

    items = [{**schema.new_item(f"w{i}", f"词{i}"), schema.SCORE_KEY: float(i)}
             for i in range(1, 6)]
    picked = mods["select"].select_items(items, 3)
    check_eq("select_items 取分数最高的 n 个",
             [i["en"] for i in picked], ["w5", "w4", "w3"])
    sampled = mods["select"].select_items(items, 2, pool_num=5)
    scores = [i[schema.SCORE_KEY] for i in sampled]
    check("select_items 概率抽样数量正确", len(sampled) == 2)
    check("select_items 结果按分数降序", scores == sorted(scores, reverse=True))

    preflight = mods["preflight"]
    check("preflight 依赖检查通过", preflight.check_dependencies(("json",)) == [])
    missing = preflight.check_dependencies(("__no_such_module__",))
    check("preflight 识别缺失依赖", len(missing) == 1 and "未安装" in missing[0])

    prompts_mod = mods["prompts"]
    prompts_mod.configure_prompts({"story_maker": "自定义故事提示词"})
    check("prompts 按 key 独立覆盖",
          prompts_mod.get_prompt("story_maker") == "自定义故事提示词")
    check("prompts 未覆盖项保持内置",
          prompts_mod.get_prompt("ranker") == prompts_mod.PROMPT_DEFAULTS["ranker"])
    prompts_mod.configure_prompts({"story_maker": "  "})
    check("prompts 空白不覆盖",
          prompts_mod.get_prompt("story_maker") == prompts_mod.PROMPT_DEFAULTS["story_maker"])


def check_io(mods: dict[str, types.ModuleType]) -> None:
    """文件、沙箱与词条库读写，全部在临时目录内完成。"""
    paths, io, schema, store = mods["paths"], mods["io"], mods["schema"], mods["store"]

    with tempfile.TemporaryDirectory() as tmp:
        os.makedirs(os.path.join(tmp, "images"))
        paths.set_workspace(tmp)
        os.makedirs(paths.data_dir(), exist_ok=True)
        os.makedirs(paths.output_dir(), exist_ok=True)

        existing = os.path.join(tmp, "a.txt")
        existing_file = open(existing, "w", encoding="utf-8")
        existing_file.close()
        check_eq("unique_path 同名时追加序号",
                 os.path.basename(io.unique_path(existing)), "a_2.txt")

        check("is_in_workspace 目录内为真", paths.is_in_workspace(os.path.join(tmp, "x.txt")))
        check("is_in_workspace 目录外为假", not paths.is_in_workspace("/etc/passwd"))
        try:
            paths.ensure_in_workspace("/etc/passwd", "测试路径")
            check("ensure_in_workspace 越界抛 ValueError", False)
        except ValueError:
            check("ensure_in_workspace 越界抛 ValueError", True)

        words = paths.words_json_path()
        store.save_items([schema.new_item("apple", "苹果")], words)
        check_eq("词条库 save/load 往返",
                 [i[schema.EN_KEY] for i in store.load_items(words)], ["apple"])

        old = os.path.join(tmp, "old.md")
        new = os.path.join(tmp, "new.md")
        dictation = os.path.join(tmp, "x_dictation.md")
        for path, mtime in ((old, 1), (new, 2), (dictation, 3)):
            handle = open(path, "w", encoding="utf-8")
            handle.close()
            os.utime(path, (mtime, mtime))
        check_eq("find_latest_md 取最新且排除默写版",
                 os.path.basename(io.find_latest_md()), "new.md")

        store.save_items([{**schema.new_item("b", "波"), schema.SCORE_KEY: 7.0},
                          schema.new_item("c", "次")], words)
        cleared = store.clear_scores(words)
        check_eq("clear_scores 统计已打分条目", cleared, 1)
        check_eq("clear_scores 全部置为未打分",
                 [i[schema.SCORE_KEY] for i in store.load_items(words)], [None, None])

        # flows 编排：images 为空时应直接返回 None，不发任何模型请求
        check("recognize_images 空目录返回 None",
              asyncio.run(mods["ocr"].recognize_images()) is None)

    config = mods["config"]
    old_env = os.environ.get("DEEPSEEK_API_KEY")
    try:
        os.environ.pop("DEEPSEEK_API_KEY", None)
        with tempfile.TemporaryDirectory() as cfg_tmp:
            ws = os.path.join(cfg_tmp, "notes")
            os.makedirs(ws)
            path, upper = config.create_template(ws)
            check_eq("模板写入工作目录根", os.path.basename(path),
                     config.CONFIG_FILENAME)
            check("工作目录无上层配置时无提示", upper is None)
            data = config.load_config(path)
            check("模板字段与约定一致",
                  sorted(data) == sorted(config.TOP_LEVEL_KEYS)
                  and data["base_url"] == config.DEFAULT_BASE_URL
                  and data["model"] == config.DEFAULT_MODEL
                  and data["api_key"] == ""
                  and sorted(data["prompts"]) == sorted(config.PROMPT_KEYS)
                  and all(v == "" for v in data["prompts"].values()))
            try:
                config.create_template(ws)
                check("已有配置文件时拒绝覆盖模板", False)
            except config.ConfigError:
                check("已有配置文件时拒绝覆盖模板", True)

            os.environ[config.API_KEY_ENV] = "sk-env"
            raw = {"api_key": "", "base_url": "https://example.com/api",
                   "model": "", "prompts": {"story_maker": "自定义故事",
                                            "ranker": "", "jsoner": "   "}}
            settings = config.resolve_settings(path, raw)
            check("api_key 为空回退环境变量", settings.api_key == "sk-env")
            check("base_url 规范化且 model 为空取内置值",
                  settings.base_url == "https://example.com/api/"
                  and settings.model == config.DEFAULT_MODEL)
            check("提示词按 key 独立覆盖",
                  settings.prompts == {"story_maker": "自定义故事"})
            raw_key = {**raw, "api_key": "sk-file"}
            check("配置 api_key 非空优先于环境变量",
                  config.resolve_settings(path, raw_key).api_key == "sk-file")

            bad = os.path.join(cfg_tmp, "bad.json")
            with open(bad, "w", encoding="utf-8") as handle:
                handle.write('{"unknown": 1}')
            try:
                config.load_config(bad)
                check("未知字段抛 ConfigError", False)
            except config.ConfigError:
                check("未知字段抛 ConfigError", True)

            parent_dir = os.path.join(cfg_tmp, "parent")
            child_dir = os.path.join(parent_dir, "child")
            os.makedirs(child_dir)
            parent_cfg = os.path.join(parent_dir, config.CONFIG_FILENAME)
            with open(parent_cfg, "w", encoding="utf-8") as handle:
                handle.write('{"api_key": "sk-parent"}')
            check_eq("向上查找命中最近的配置",
                     config.discover_config(child_dir), parent_cfg)
            _, upper = config.create_template(child_dir)
            check_eq("上层有配置时生成模板并返回提示路径", upper, parent_cfg)

            found_missing = config.check_api_key(config.DEFAULT_BASE_URL, "")
            check("空 Key 判定为缺失", found_missing.kind == "missing")
            found_invalid = config.check_api_key(config.DEFAULT_BASE_URL, "sk-a b")
            check("含空白 Key 判定为无效", found_invalid.kind == "invalid")
    finally:
        if old_env is None:
            os.environ.pop(config.API_KEY_ENV, None)
        else:
            os.environ[config.API_KEY_ENV] = old_env


def resolve_module(current: str, level: int, module: str | None) -> str:
    """把相对导入还原成绝对模块名。"""
    if level == 0:
        return module or ""
    parts = current.split(".")[:-level]
    if module:
        parts.extend(module.split("."))
    return ".".join(parts)


def iter_modules() -> list[tuple[Path, str]]:
    """遍历 src 下所有业务模块，排除测试与脚本目录。"""
    found: list[tuple[Path, str]] = []
    for path in sorted(SRC.rglob("*.py")):
        rel = path.relative_to(SRC)
        if rel.parts[0] in {"scripts", "test", "__pycache__"}:
            continue
        parts = rel.with_suffix("").parts
        if parts[-1] == "__init__":
            parts = parts[:-1]
        found.append((path, ".".join(parts)))
    return found


def iter_imports(path: Path, module: str) -> list[str]:
    """返回该文件所有内部依赖的绝对模块名（外部库忽略）。"""
    tree = ast.parse(path.read_text(encoding="utf-8"))
    targets: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom):
            targets.append(resolve_module(module, node.level or 0, node.module))
        elif isinstance(node, ast.Import):
            targets.extend(alias.name for alias in node.names)
    return targets


def check_layers(strict: bool) -> None:
    """检查依赖方向：禁止依赖更高层，flows 内禁止白名单外的横向依赖。"""
    violations: list[str] = []
    legacy: list[str] = []
    checked = 0
    for path, module in iter_modules():
        source_pkg = module.split(".")[0]
        source_layer = LAYERS.get(source_pkg)
        for target in iter_imports(path, module):
            target_pkg = target.split(".")[0]
            if target_pkg not in INTERNAL_PACKAGES:
                continue  # 标准库或第三方，不参与分层
            target_layer = LAYERS.get(target_pkg)
            if source_layer is None or target_layer is None:
                legacy.append(f"{module} → {target}")
                continue
            checked += 1
            if target_layer > source_layer:
                violations.append(
                    f"{module} → {target}（反向：第 {source_layer} 层依赖第 {target_layer} 层）")
            elif (source_layer == target_layer == LAYERS["flows"]
                  and module != target and (module, target) not in FLOWS_WHITELIST):
                violations.append(f"{module} → {target}（flows 横向依赖未列入白名单）")

    if legacy:
        print(f"  跳过 {len(legacy)} 处依赖：仍指向未迁移的 {sorted({t.split('.')[0] for t in legacy})}")
    print(f"  已检查 {checked} 处分层依赖")
    if violations:
        for item in violations:
            print(f"  FAIL {item}")
        if strict:
            FAILED.extend(violations)
        else:
            print("  （未加 --strict-layers，本次只报告不拦截）")
    else:
        print("  OK   依赖方向全部单向")


def main() -> int:
    install_stubs()
    strict = "--strict-layers" in sys.argv

    print("[1/5] 导入全部模块")
    mods = import_all()
    print(f"  OK   已导入 {len(mods)} 个模块 + {len(ENTRIES)} 个入口")

    print("[2/5] 重量级依赖隔离")
    check("导入全模块后未加载 pdfpecker", "pdfpecker" not in sys.modules,
          "pdfpecker 应在 md_to_pdf 内懒加载")

    print("[3/5] 纯函数行为")
    check_pure(mods)

    print("[4/5] 文件与词条库")
    check_io(mods)

    print("[5/5] 模块依赖方向")
    check_layers(strict)

    print()
    if FAILED:
        print(f"失败 {len(FAILED)} 项：{', '.join(FAILED)}")
        return 1
    print("全部通过")
    return 0


if __name__ == "__main__":
    sys.exit(main())
