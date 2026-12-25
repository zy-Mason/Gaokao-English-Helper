# 项目规范（Project Conventions）

> 面向所有改代码、写文档、加测试的人。架构与流程见[开发者手册](DEVELOPER.md)，各包细节见 [src 总览](../src/README.md)及其子包 README，使用说明见[用户手册](USER.md)。
>
> **第 0 条原则：每条规范都要有守护。** 能自动判定的写在“守护”列；不能的标明“人工评审”并在评审时检查。没有守护的规则会腐化，宁可不写。

## 0. 总览

| 编号                   | 规范                    | 守护                                                                                                                                                                            |
| -------------------- | --------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [C1](#c1-单向依赖不得反向)   | 依赖单向，不得反向             | [verify-layers](../tests/VERIFY.md#verify-layers)                                                                                                                             |
| [C2](#c2-公开接口与下划线私有) | 下划线不对外暴露，`__all__` 齐全 | [verify-public-api](../tests/VERIFY.md#verify-public-api)                                                                                                                     |
| [C3](#c3-文档与代码对齐)    | 文档与代码对齐，每包一份 README   | [verify-docs](../tests/VERIFY.md#verify-docs)                                                                                                                                 |
| [C4](#c4-测试覆盖率与类型检查) | 测试分层，覆盖率与类型守住基线       | [verify-test-hygiene](../tests/VERIFY.md#verify-test-hygiene) + [收集阶段校验](../tests/VERIFY.md#收集阶段校验) + [覆盖率门禁](../tests/VERIFY.md#覆盖率门禁) + [类型检查门禁](../tests/VERIFY.md#类型检查门禁) |
| [C5](#c5-提交前自检)      | 改动一次到位                | 人工评审                                                                                                                                                                          |
| [C6](#c6-规范自身的修改)    | 规范自身有变更流程             | 人工评审                                                                                                                                                                          |
| [C7](#c7-错误处理)       | 禁止无说明地吞异常             | 人工评审                                                                                                                                                                          |
| [C8](#c8-菜单选项同步)     | 菜单三处同步                | [verify-menu](../tests/VERIFY.md#verify-menu)                                                                                                                                 |

## C1 单向依赖，不得反向

```
infra(0) / llm(0)  →  core(1)  →  flows(2)  →  main_cli / main_web(3)
```

- **C1.1** 只能依赖同层或更低层：`infra`、`llm` 不依赖内部包，`core` 只依赖第 0 层，`flows` 依赖第 0、1 层及白名单内的同层模块。
- **C1.2** `llm` 与 `infra` 互不依赖：`llm` 不发业务 JSON，`infra` 不调模型。两者的默认配置值在 `llm/client.py` 与 `infra/config.py` 中人工同步，改一处必须改另一处。
- **C1.3** `flows` 同层横向依赖必须登记在 `tests/integration/contracts/test_verify_layers.py` 的 `FLOWS_WHITELIST` 并注明理由，清单以该文件为准；没登记就是违规。
- **C1.4** 包内与跨包一律相对导入，不写 `sys.path` 补丁或顶层包名；`src/dev/` 不参与分层检查，但业务逻辑要落到 `flows/` 或 `infra/`。

**为什么**：分层是唯一的可维护性护栏；反向依赖会成环、把模型调用带进纯逻辑、让改动影响面不可判断。

**怎么判、怎么改**：`pytest tests/integration/contracts/test_verify_layers.py`。把依赖改成参数传入、把公共部分下沉到低层，或登记白名单并写明理由。

## C2 公开接口与下划线私有

- **C2.1** 每个模块（含 `__init__.py`、两个入口与 `dev/` 脚本）都必须用字面量列表声明 `__all__`：无重复、无下划线名、无幽灵名，自身定义的公开函数/类/常量全部列入；包 `__init__.py` 统一 `__all__ = []`。
- **C2.2** 单下划线开头为模块私有；`__dunder__` 是 Python 协议名，不算私有。
- **C2.3** 跨模块只能导入目标 `__all__` 中的公开名称，禁止导入私有名称、私有模块或 `from x import *`；新增公开名必须同步写进 `__all__`。
- **C2.4** 测试可调用私有名称（白盒测试放 `*_private.py`），但不要为测试在生产代码保留无人使用的私有名；类内部辅助方法同样用下划线开头；测试改私有实现时同步改测试，不要用测试绑死实现细节。

**为什么**：`__all__` 是模块对外的唯一合同，下划线表示内部实现可改，两者让重构不牵连全仓。

**怎么判、怎么改**：`pytest tests/integration/contracts/test_verify_public_api.py`。漏列的公开名补进 `__all__`；不该对外的改名加下划线。

## C3 文档与代码对齐

**文档分工**（一份信息只放一处，其他地方只链接、不复述）

| 文档                                                                    | 写什么                                  | 不写什么                  |
| --------------------------------------------------------------------- | ------------------------------------ | --------------------- |
| 各包 README（含 [src 总览](../src/README.md) 与 [dev](../src/dev/README.md)） | 本包定位、模块清单、边界 | 不写逐模块实现摘要、业务流程教程、使用步骤 |
| 模块 docstring                                                          | 一句话职责（做什么、返回什么）                      | 不写长篇实现细节              |
| [开发者手册](DEVELOPER.md)                                                 | 架构总览、模块地图大纲、数据契约、决策索引、并发参数、扩展指南、已知边界 | 不复述包 README、决策过程与测试清单 |
| [项目规范](CONVENTIONS.md)（本文）                                            | 硬约束与判定方式                             | 不写模块怎么用               |
| [用户手册](USER.md)                                                       | 安装、启动、菜单项、产物、常见问题                    | 不写内部实现                |
| [测试指南](../tests/README.md)                                            | 测试分层、公开/私有约定、夹具、断言原则与命令 | 不写业务实现 |
| [门禁清单](../tests/VERIFY.md) | 门禁约定、边界、新增流程与逐条清单 | 不重复规范条文 |
| [决策记录](decision/README.md)                                            | 背景、选项、决定、后果与验证                       | 不复制规范条文与使用步骤          |
| [AGENTS.md](../AGENTS.md)                                             | agent 常驻命令、必读顺序与事实归属入口               | 不写细节，只链接              |

- **C3.1** 每个包目录（`src/` 及下一级目录）必须有 `README.md`，只写本包定位、模块清单与边界；实现细节以模块 docstring 与代码为准，不在 README 维护第二份摘要。
- **C3.2** 每个模块必须有非空中文 docstring 说明职责；改职责同步改 docstring。
- **C3.4** `docs/DEVELOPER.md` §2 只保留模块地图大纲并链到对应包 README；公开接口与实现细节以模块 docstring 与 `__all__` 为准。
- **C3.5** 文档中反引号引用的路径、模块名、公开名称必须真实存在；范围含 `docs/`、各包 README、`AGENTS.md`、`tests/README.md` 与 `tests/VERIFY.md`。
- **C3.6** `docs/` 顶层文档登记在 [docs/README.md](README.md)，决策文档登记在 [docs/decision/README.md](decision/README.md)；文档间相对链接与锚点必须能打开，`docs/README.md` 只链接决策目录入口。
- **C3.7** 代码与文档同一提交对齐：改公开名同步 `__all__` 与 docstring；改分层同步开发者手册与本规范 C1；改数据契约同步开发者手册与提示词说明。包 README 不要求逐函数同步；对应 docstring 或契约说明没改，视为改动未完成。
- **C3.8** 文档只写当前状态，不写过期进度；设计取舍写进[决策记录](decision/README.md)，写入门槛见该文件。

**怎么判**：`pytest tests/integration/contracts/test_verify_docs.py`，报错会给出文件、行号与具体失效引用。

## C4 测试、覆盖率与类型检查

- **C4.1** 用例放对应目录、只带对应 marker；`--strict-markers` 与 `tests/conftest.py` 在收集阶段校验，规则见 [tests/README.md §1](../tests/README.md#1-分层与判定)。
- **C4.2** 默认离线测试不联网、不需要 API Key；模型调用用 stub/mock 隔离。
- **C4.3** 新增功能必须有测试；修 bug 先补复现用例；真实调模型的回归放 `tests/live` 或 `src/dev/`，不进默认测试。
- **C4.4** 覆盖率口径见 `.coveragerc`（`source = src`，豁免 `dev/*`、`main_cli.py`、`main_web.py`、`infra/pdf.py`：手动脚本、交互/UI 入口与懒加载的 PDF 依赖，豁免不等于可以不测）；不要为凑数字写空壳用例。
- **C4.5** 覆盖率是棘轮：`.coveragerc` 的 `fail_under` 只能往上抬，覆盖率提升后同步按实测值抬高底线，别让底线长期滞后；当前值以配置为准。
- **C4.6** `pytest --cov` 跌破 `fail_under` 直接失败；提交前本地执行。`main` 受分支保护，提交必须已有 CI 检查“离线测试与类型检查”的成功结果才能推送或合并（对管理员同样生效，不要求 PR、不限制直接推送）；CI 触发与保护配置见 [门禁清单 · CI 自动执行](../tests/VERIFY.md#ci-自动执行)，推送流程见[开发者手册 §6.3](DEVELOPER.md#63-推送与分支保护)。
- **C4.7** `python -m mypy` 必须 0 报错（配置见 `mypy.ini`，目标 Python 3.11）：新函数写全参数与返回注解；`# type: ignore[...]` 必须带错误码与原因；`openai` / `nicegui` / `pdfpecker` 走 `ignore_missing_imports`，装与不装依赖两种环境都要零报错；不要为了过检查去改依赖清单。
- **C4.8** 公开测试只通过 `__all__` 公开名称断言行为，不得导入、访问或打桩 `src` 下划线成员；白盒测试放 `*_private.py`。
- **C4.10** 测试目录结构以 [tests/README.md §1](../tests/README.md#1-分层与判定)为准，测试文件不得散放在分层根目录；新增/改名子目录前先改规则与契约测试。

**怎么判**：按 [测试指南 · 常用命令](../tests/README.md#常用命令)运行 `pytest`、`pytest --cov` 与 `python -m mypy`；门禁定义见 [tests/VERIFY.md](../tests/VERIFY.md)。

## C5 提交前自检

命令见 [测试指南 · 常用命令](../tests/README.md#常用命令)，至少跑通 `pytest`、`pytest --cov` 与 `python -m mypy`。逐项确认：

1. 三条命令全部通过，没有为覆盖率写空壳用例。
2. 新增/改名的公开名已进 `__all__`；没有反向依赖或未登记的横向依赖。
3. 改到的模块 docstring 已同步；包定位或边界变化时同步包 README；架构/数据契约/参数改动同步 `docs/DEVELOPER.md`；长期取舍按决策门槛写进 `docs/decision/`。
4. 新增文档已登记 `docs/README.md`，决策文档已登记 `docs/decision/README.md`，门禁变动已同步 `tests/VERIFY.md`。
5. 改数据字段或提示词时，按[开发者手册 · 数据契约](DEVELOPER.md#3-数据契约)列出的四处同步。
6. 文件首行是 `# Copyright (C) 2026 Mason 朱懿`；docstring 与注释用中文；新增/改动的 `except` 块没有无说明的 `pass`/`...`（见 C7）。
7. 菜单项已按 C8 三处同步。

## C6 规范自身的修改

- 新增规则必须同时回答三件事：**违反长什么样、怎么判定（测试或人工评审）、违反了怎么改**；答不上就别加。
- 规则编号 C1–C8 不复用、不跳号重排；删规则留空号并在提交信息里说明。
- 规范与代码冲突时同一提交内对齐；改规则时同步“守护”列与 [tests/VERIFY.md](../tests/VERIFY.md)。

## C7 错误处理

- **C7.1** 禁止无说明地吞异常：`except` 块不得只写 `pass` 或 `...`；确需忽略的写具体异常并用注释说明为何安全。
- **C7.2** 其余异常要么带上下文记录日志、要么转成面向用户的提示、要么继续抛出；不要用裸 `except:`。
- **C7.3** 由人工评审守护，提交前按 C5 检查新增或改动的 `except` 块。

**为什么**：静默失败在用户那里表现为“没反应”，日志里也查不到原因。

## C8 菜单选项同步

- **C8.1** `main_cli.MENU` 文案编号、`CHOICES` 集合与 `run_choice` 的 `choice == "N"` 分支必须一致，新增、删除或改编号时三处同一次改完。
- **C8.2** 选项 `0` 只用于退出，不进 `CHOICES`；每个非 0 选项在三处都有对应项。
- **C8.3** 由 `tests/integration/contracts/test_verify_menu.py` 守护，负向对照覆盖编号与分支不一致。

**为什么**：菜单是命令行唯一入口，三处漏一处会让选项“看得见选不到”或“选得到没实现”。
