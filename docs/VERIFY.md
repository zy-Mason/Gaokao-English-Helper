# 门禁体系（Verify）

> 返回：[项目文档导航](README.md)｜[项目规范](CONVENTIONS.md)｜[门禁清单](../tests/VERIFY.md)

本页说明仓库门禁的**约定与流程**：门禁是什么、怎么命名、怎么运行、怎么新增。逐条门禁的检查内容、实现文件、守护规范与运行命令只维护在 [tests/VERIFY.md](../tests/VERIFY.md)，本页不复述清单。

## 门禁是什么

[项目规范](CONVENTIONS.md) 第 0 条要求每条规范都有守护。门禁就是把规范落成可重复执行的检查：能自动判定的写成测试或配置门禁，不能自动判定的标明“人工评审”并在评审时逐项检查。

当前门禁分三类：

- **verify 契约门禁**：`tests/integration/contracts/test_verify_*.py`，用 pytest 执行，覆盖导入链、分层、公开接口、文档对齐、菜单同步与测试卫生；
- **收集阶段门禁**：`tests/conftest.py` 校验测试目录与 marker 一致、跳过未显式指定的在线测试；
- **工具门禁**：`.coveragerc` 的覆盖率底线与 `mypy.ini` 的类型检查。

逐条清单见 [tests/VERIFY.md](../tests/VERIFY.md)。

## 命名约定

- 门禁实现文件放在 `tests/integration/contracts/`，文件名**含 `verify`**，并保留 `test_` 前缀：`test_verify_<name>.py`。
- 保留 `test_` 前缀是为了让默认 `pytest` 自动收集；只改成 `verify_*.py` 会让门禁从默认测试里消失。
- 门禁名用 `verify-<name>`（如 `verify-layers`），与 `tests/VERIFY.md` 的小节标题一致，方便规范条目直接链接。

## 运行方式

```powershell
pytest                                                       # 默认离线测试，包含全部 verify 门禁
pytest tests/integration/contracts/test_verify_docs.py       # 只跑单个门禁
pytest --cov                                                 # 覆盖率门禁（需安装 pytest-cov）
python -m mypy                                               # 类型检查门禁
```

门禁必须可离线执行：不联网、不需要 API Key；真实模型调用只放在 `tests/live/` 或 `src/dev/`，不进入默认门禁。

## 新增门禁

1. 在 `tests/integration/contracts/` 新增 `test_verify_<name>.py`，写清检查对象、失败信息与修复提示。
2. 在 [tests/VERIFY.md](../tests/VERIFY.md) 增加对应小节。
3. 在 [tests/README.md](../tests/README.md) 的测试文件清单登记该文件。
4. 在 [CONVENTIONS.md](CONVENTIONS.md) 对应规范条目的“守护”列链接到 `tests/VERIFY.md` 的小节。
5. 若影响 agent 的常驻命令或必读顺序，同步 [AGENTS.md](../AGENTS.md)。

## 门禁的边界

- 门禁只证明它检查的那条契约，不等于行为全部正确；真实模型链路与产品行为仍需 `tests/fixtures/` 样本、`tests/live/` 或人工验证。
- 扫描型门禁自身要有负向对照：在临时目录构造一条违规并断言能被抓出，避免扫描路径或解析逻辑写错后门禁静默永远通过。
- 规范新增或修改时，必须同时回答“违反时长什么样、怎么判定、违反了怎么改”，答不上就不要加规则。
- 门禁失败信息要指出具体文件、位置与违规对象，避免只报“断言失败”。
