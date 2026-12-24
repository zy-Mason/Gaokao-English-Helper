# 门禁清单（tests/VERIFY）

> 返回：[测试指南](README.md)｜[门禁体系说明](../docs/VERIFY.md)｜[项目规范](../docs/CONVENTIONS.md)

本文件是仓库门禁的**权威清单**：每个门禁检查什么、由哪个文件实现、守护哪条规范、怎么运行，都只在这里维护。`docs/CONVENTIONS.md` 的“守护”列和 `docs/VERIFY.md` 只链接到这里，不复述清单。

门禁实现文件统一放在 `tests/integration/contracts/`，文件名含 `verify` 且保留 `test_` 前缀（`test_verify_*.py`），这样默认 `pytest` 会自动收集执行。每个扫描型门禁都自带负向对照用例（在临时目录构造违规），证明违规真的会被抓出来；`test_verify_import_chain.py` 直接验证导入后的运行时状态，没有扫描器需要负向对照。

## 运行方式

```powershell
pytest                                                        # 离线测试，包含全部 verify 门禁
pytest tests/integration/contracts/test_verify_docs.py        # 只跑单个门禁
pytest --cov                                                  # 离线测试 + 覆盖率门禁
python -m mypy                                                # 类型检查门禁
```

## verify-import-chain

- **实现**：`tests/integration/contracts/test_verify_import_chain.py`
- **检查**：四个业务包（`infra`、`core`、`llm`、`flows`）与两个入口（`main_cli`、`main_web`）都能导入；导入全部模块后 `pdfpecker` 不在 `sys.modules` 中（懒加载契约）。
- **守护**：C1 分层与导入链；决策 [0001](../docs/decision/0001-pdfpecker-lazy-load.md)（pdfpecker 懒加载）。
- **运行**：`pytest tests/integration/contracts/test_verify_import_chain.py`

## verify-layers

- **实现**：`tests/integration/contracts/test_verify_layers.py`
- **检查**：依赖只允许自下而上单向（`infra(0)` / `llm(0)` → `core(1)` → `flows(2)` → `main(3)`）；`flows` 同层横向依赖必须在 `FLOWS_WHITELIST` 内。
- **守护**：C1.1–C1.3。
- **运行**：`pytest tests/integration/contracts/test_verify_layers.py`

## verify-public-api

- **实现**：`tests/integration/contracts/test_verify_public_api.py`
- **检查**：每个模块用字面量声明 `__all__`，无重复、无下划线名称、无幽灵名称、公开定义齐全；跨模块只导入目标 `__all__` 中的公开名称，禁止私有名称与星号导入。
- **守护**：C2.1–C2.4。
- **运行**：`pytest tests/integration/contracts/test_verify_public_api.py`

## verify-docs

- **实现**：`tests/integration/contracts/test_verify_docs.py`
- **检查**：`src` 根与每个一级子目录有 README；每个模块有非空 docstring 且被所属包 README 提到；`docs/` 顶层文档登记在 `docs/README.md`、`docs/decision/` 文档登记在 `docs/decision/README.md`；文档里的相对链接、锚点与反引号引用的路径/模块/公开名称真实存在（检查范围含 `AGENTS.md`、`tests/VERIFY.md`、`tests/README.md` 与 `docs/decision/*.md`）。
- **守护**：C3.1–C3.6。
- **运行**：`pytest tests/integration/contracts/test_verify_docs.py`

## verify-menu

- **实现**：`tests/integration/contracts/test_verify_menu.py`
- **检查**：`main_cli.MENU` 文案编号、`CHOICES` 集合、`run_choice` 分支三处同步。
- **守护**：C4.3 仓库级契约（菜单同步）。
- **运行**：`pytest tests/integration/contracts/test_verify_menu.py`

## verify-test-hygiene

- **实现**：`tests/integration/contracts/test_verify_test_hygiene.py`
- **检查**：公开测试不导入、访问或打桩 `src` 的下划线成员；每个 `tests/unit`、`tests/integration` 下的测试文件都登记在 `tests/README.md`；`tests/unit` 子目录与 `src` 五个包一一对应、`tests/integration` 子目录固定为 `contracts` / `flows` / `app` / `llm`，测试文件不散放在分层根目录。
- **守护**：C4.8–C4.10。
- **运行**：`pytest tests/integration/contracts/test_verify_test_hygiene.py`

## 非 verify 文件门禁

以下门禁由配置或 pytest 收集阶段执行，不单独放在 `test_verify_*.py` 文件里，但同样属于仓库门禁。

### 收集阶段校验

- **实现**：`tests/conftest.py`（`pytest_collection_modifyitems`、`pytest_ignore_collect`）
- **检查**：每个用例必须位于 `tests/unit`、`tests/integration` 或 `tests/live` 下，且只带与目录一致的 marker；未显式指定 `tests/live` 时跳过在线测试收集。
- **守护**：C4.1、C4.2。

### 覆盖率门禁

- **实现**：`.coveragerc` + `pytest-cov`
- **检查**：`source = src`，忽略 `dev/*`、`main_cli.py`、`main_web.py`、`infra/pdf.py`，覆盖率不得低于 `fail_under = 94`。
- **守护**：C4.4–C4.6。

### 类型检查门禁

- **实现**：`mypy.ini`
- **检查**：`files = src`，目标 Python 3.11，必须 0 报错。
- **守护**：C4.7。

## 新增门禁

1. 在 `tests/integration/contracts/` 新增 `test_verify_<name>.py`（文件名含 `verify`，保留 `test_` 前缀）。
2. 在本文件增加对应小节，写清检查内容、守护规范与运行方式。
3. 在 `tests/README.md` 的测试文件清单登记该文件。
4. 在 `docs/CONVENTIONS.md` 对应规范条目的“守护”列链接到本文件的小节。
5. 若影响 agent 的常驻命令或必读顺序，同步 `AGENTS.md`。
