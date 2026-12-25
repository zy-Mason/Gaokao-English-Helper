# 门禁体系（Verify）

> 返回：[项目文档导航](README.md)｜[项目规范](CONVENTIONS.md)｜[门禁清单](../tests/VERIFY.md)

本页说明仓库门禁的约定与流程：怎么命名、怎么运行、怎么新增。逐条门禁的检查内容、实现文件、守护规范与运行命令只在 [tests/VERIFY.md](../tests/VERIFY.md) 维护，本页不复述。

## 约定

- 每条规范都要有守护（[项目规范](CONVENTIONS.md) 第 0 条）：能自动判定的写成测试或配置门禁，不能自动判定的标明“人工评审”。门禁分三类：`tests/integration/contracts/test_verify_*.py` 契约门禁、`tests/conftest.py` 收集阶段门禁、`.coveragerc` 与 `mypy.ini` 工具门禁。
- 实现文件放在 `tests/integration/contracts/`，文件名保持 `test_verify_<name>.py`：保留 `test_` 前缀才会被默认 `pytest` 收集；门禁名 `verify-<name>` 与 `tests/VERIFY.md` 的小节标题一致。
- 门禁必须可离线执行：不联网、不需要 API Key；真实模型调用只放在 `tests/live/` 或 `src/dev/`。通用命令见 [测试指南 · 常用命令](../tests/README.md#常用命令)。
- 任意分支 push 与每个 PR 由 GitHub Actions 自动运行全部门禁：只安装 `src/requirements-dev.txt`，执行 `python -m pytest --cov`（含全部离线测试与契约门禁）与 `python -m mypy`，不运行 `tests/live`；`main` 分支保护要求该检查通过（对管理员同样生效、不要求 PR、不限制推送）。详见 [门禁清单 · CI 自动执行](../tests/VERIFY.md#ci-自动执行)。

## 新增门禁

1. 在 `tests/integration/contracts/` 新增 `test_verify_<name>.py`，写清检查对象、失败信息与修复提示。
2. 在 [tests/VERIFY.md](../tests/VERIFY.md) 增加对应小节，并在 [tests/README.md](../tests/README.md) 的测试文件清单登记该文件。
3. 在 [CONVENTIONS.md](CONVENTIONS.md) 对应规范的“守护”列链接到新小节；若影响 agent 的常驻命令或必读顺序，同步 [AGENTS.md](../AGENTS.md)。

## 门禁的边界

- 门禁只证明它检查的那条契约，不等于行为全部正确；真实模型链路与产品行为仍需 `tests/fixtures/` 样本、`tests/live/` 或人工验证。
- 扫描型门禁自身要有负向对照：在临时目录构造一条违规并断言能被抓出，避免扫描路径或解析逻辑写错后门禁静默永远通过。
- 规范新增或修改时，必须同时回答“违反长什么样、怎么判定、违反了怎么改”，答不上就不要加规则。
- 门禁失败信息要指出具体文件、位置与违规对象，避免只报“断言失败”。
