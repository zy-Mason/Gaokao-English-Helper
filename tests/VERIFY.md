# 门禁清单（tests/VERIFY）

> 返回：[测试指南](README.md)｜[项目规范](../docs/CONVENTIONS.md)｜[开发者手册](../docs/DEVELOPER.md)

本文件是仓库门禁的**唯一清单与说明**：门禁的约定、边界、逐条内容、实现文件、守护规范、运行与新增流程都在这里维护；`docs/CONVENTIONS.md` 的“守护”列只链接到本文件，不复述清单。

## 约定

- 每条规范都要有守护（[项目规范](../docs/CONVENTIONS.md) 第 0 条）：能自动判定的写成测试或配置门禁，不能自动判定的标明“人工评审”。门禁分三类：`tests/integration/contracts/test_verify_*.py` 契约门禁、`tests/conftest.py` 收集阶段门禁、`.coveragerc` 与 `mypy.ini` 工具门禁。
- 实现文件放在 `tests/integration/contracts/`，文件名保持 `test_verify_<name>.py`：保留 `test_` 前缀才会被默认 `pytest` 收集；门禁名 `verify-<name>` 与本文件小节标题一致。
- 门禁必须可离线执行：不联网、不需要 API Key；真实模型调用只放在 `tests/live/` 或 `src/dev/`。通用命令见 [测试指南 · 常用命令](README.md#常用命令)。

## verify-import-chain

- **实现**：`tests/integration/contracts/test_verify_import_chain.py`
- **检查**：四个业务包（`infra`、`core`、`llm`、`flows`）与入口（`main_cli`、`main_headless`）都能导入；导入全部模块后 `pdfpecker` 不在 `sys.modules` 中（懒加载契约）。
- **守护**：C1 依赖规范（分层与导入链）；决策 [0001](../docs/decision/0001-pdfpecker-lazy-load.md)（pdfpecker 懒加载）。
- **运行**：`pytest tests/integration/contracts/test_verify_import_chain.py`

## verify-layers

- **实现**：`tests/integration/contracts/test_verify_layers.py`
- **检查**：依赖只允许自下而上单向（`infra(0)` / `llm(0)` → `core(1)` → `flows(2)` → `main_cli(3)` / `main_headless(3)`）；`flows` 同层横向依赖必须在 `FLOWS_WHITELIST` 内。
- **守护**：C1.1–C1.3。
- **运行**：`pytest tests/integration/contracts/test_verify_layers.py`

## verify-public-api

- **实现**：`tests/integration/contracts/test_verify_public_api.py`
- **检查**：每个模块用字面量声明 `__all__`，无重复、无下划线名称、无幽灵名称、公开定义齐全；跨模块只导入目标 `__all__` 中的公开名称，禁止私有名称与星号导入。
- **守护**：C1.5–C1.8。
- **运行**：`pytest tests/integration/contracts/test_verify_public_api.py`

## verify-docs

- **实现**：`tests/integration/contracts/test_verify_docs.py`
- **检查**：`src` 根与每个一级子目录有 README；每个模块有非空 docstring；`docs/` 顶层文档登记在 `docs/README.md`、`docs/decision/` 文档登记在 `docs/decision/README.md`；文档里的相对链接、锚点与反引号引用的路径/模块/公开名称真实存在（检查范围含 `AGENTS.md`、`tests/VERIFY.md`、`tests/README.md` 与 `docs/decision/*.md`）。
- **守护**：C3.1、C3.2、C3.3–C3.5（自动）；C3.6、C3.7、C3.8（人工评审，按 [W1](../docs/CONVENTIONS.md#w1-提交前自检) 自检；门禁只检查结构性对齐，不判定文档是否列流水账）。
- **运行**：`pytest tests/integration/contracts/test_verify_docs.py`

## verify-docstrings

- **实现**：`tests/integration/contracts/test_verify_docstrings.py`
- **检查**：`src` 下全部函数（含私有函数、类方法、异步函数与嵌套函数）的 docstring 采用中文 Google 风格，有非 `self`/`cls` 参数时必须有 `Args:` 段并逐个列出参数及含义，所有函数必须有 `Returns:` 段并说明返回值含义（无返回值写「无返回值」）；不重复写括号类型。
- **守护**：C4.4。
- **运行**：`pytest tests/integration/contracts/test_verify_docstrings.py`

## verify-test-hygiene

- **实现**：`tests/integration/contracts/test_verify_test_hygiene.py`
- **检查**：公开测试不导入、访问或打桩 `src` 的下划线成员；`tests/unit` 子目录与 `src` 五个包一一对应、`tests/integration` 子目录固定为 `contracts` / `flows` / `app` / `llm`，测试文件不散放在分层根目录。
- **守护**：C2.8、C2.9。
- **运行**：`pytest tests/integration/contracts/test_verify_test_hygiene.py`

## 非 verify 文件门禁

以下门禁由配置或 pytest 收集阶段执行，不单独放在 `test_verify_*.py` 文件里，但同样属于仓库门禁。

### 收集阶段校验

- **实现**：`tests/conftest.py`（`pytest_collection_modifyitems`、`pytest_ignore_collect`）
- **检查**：每个用例必须位于 `tests/unit`、`tests/integration` 或 `tests/live` 下，且只带与目录一致的 marker；未显式指定 `tests/live` 时跳过在线测试收集。
- **守护**：C2.1、C2.2。

### 覆盖率门禁

- **实现**：`.coveragerc` + `pytest-cov`
- **检查**：`source = src`，忽略 `dev/*`、`main_cli.py`、`infra/pdf.py`，覆盖率不得低于 `fail_under = 94`。
- **守护**：C2.4–C2.6。

### 类型检查门禁

- **实现**：`mypy.ini`
- **检查**：`files = src`，目标 Python 3.11，必须 0 报错。
- **守护**：C2.7。

## CI 自动执行

- **实现**：`.github/workflows/ci.yml`（GitHub Actions）
- **触发**：任意分支 push（含 `main`）与任意 pull request；同一分支的新运行会取消尚未完成的旧运行。
- **检查**：在 `ubuntu-latest` 上用 Python 3.11，只安装 `src/requirements-dev.txt`，依次执行 `python -m pytest --cov`（全部离线测试与上述契约门禁，覆盖率跌破 `fail_under` 即失败）与 `python -m mypy`；不安装运行时依赖，不运行 `tests/live`。
- **分支保护**：`main` 要求 GitHub Actions 的检查“离线测试与类型检查”通过（`enforce_admins` 开启、不要求 PR、不限制推送、禁止强推与删除）。提交的 SHA 必须已有成功检查才能推送或合并，步骤见 [开发者手册 · 推送与分支保护](../docs/DEVELOPER.md#63-推送与分支保护)。
- **取舍**：见 [决策 0014](../docs/decision/0014-continuous-integration.md) 与 [决策 0015](../docs/decision/0015-main-branch-protection.md)。
- **守护**：C2.6、C2.7。
- **运行**：推送到任意分支或发起 PR 后自动执行，也可在 GitHub Actions 页面手动重跑；本地等价命令见 [测试指南 · 常用命令](README.md#常用命令)。

## 门禁的边界

- 门禁只证明它检查的那条契约，不等于行为全部正确；真实模型链路与产品行为仍需 `tests/fixtures/` 样本、`tests/live/` 或人工验证。
- 扫描型门禁自身要有负向对照：在临时目录构造一条违规并断言能被抓出，避免扫描路径或解析逻辑写错后门禁静默永远通过。
- 规范新增或修改时，必须同时回答“违反长什么样、怎么判定、违反了怎么改”，答不上就不要加规则。
- 门禁失败信息要指出具体文件、位置与违规对象，避免只报“断言失败”。

## 新增门禁

1. 在 `tests/integration/contracts/` 新增 `test_verify_<name>.py`，写清检查对象、失败信息与修复提示。
2. 在本文件增加对应小节。
3. 在 [CONVENTIONS.md](../docs/CONVENTIONS.md) 对应规范的“守护”列链接到新小节；若影响 agent 的常驻命令或阅读顺序，同步 [AGENTS.md](../AGENTS.md)。
