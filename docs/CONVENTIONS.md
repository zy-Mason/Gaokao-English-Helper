# 项目规范（Project Conventions）

> 面向所有改代码、写文档、加测试的人。架构与流程见[开发者手册](DEVELOPER.md)，各包细节见[src 总览](../src/README.md)及其子包 README，使用说明见[用户手册](USER.md)。
>
> **第 0 条原则：每条规范都要有守护。** 有自动化测试的写在“守护”列里；没有的必须标明“人工评审”，并在评审时逐项检查。没有守护的规则会腐化，所以宁可不写，也不要写了没人管。

## 0. 总览

| 编号 | 规范 | 违反时的表现 | 守护 |
| --- | --- | --- | --- |
| [C1](#c1-单向依赖不得反向) | 依赖单向，不得反向 | 低层 import 高层、`flows` 私自横向依赖 | [verify-layers](../tests/VERIFY.md#verify-layers) |
| [C2](#c2-公开接口与下划线私有) | 下划线不对外暴露，`__all__` 齐全 | 模块缺 `__all__`、跨模块导入私有名、星号导入 | [verify-public-api](../tests/VERIFY.md#verify-public-api) |
| [C3](#c3-文档与代码对齐) | 文档与代码对齐，每包一份 README | 文档引用不存在的路径/名称、模块没有归属说明、旧文档与新代码打架 | [verify-docs](../tests/VERIFY.md#verify-docs) |
| [C4](#c4-测试覆盖率与类型检查) | 测试分层，覆盖率与类型守住基线 | 用例漏标 marker、默认测试联网、覆盖率跌破底线、类型注解对不上 mypy | [verify-test-hygiene](../tests/VERIFY.md#verify-test-hygiene) + [收集阶段校验](../tests/VERIFY.md#收集阶段校验) + [覆盖率门禁](../tests/VERIFY.md#覆盖率门禁) + [类型检查门禁](../tests/VERIFY.md#类型检查门禁) |
| [C5](#c5-提交前自检) | 改动一次到位 | 改完接口忘了改文档/`__all__` | 人工评审（见检查清单） |
| [C7](#c7-错误处理) | 禁止无说明地吞异常 | `except ...: pass` 不写原因、异常被静默忽略 | 人工评审（见检查清单） |
| [C8](#c8-菜单选项同步) | 菜单三处同步 | 菜单文案、`CHOICES` 与 `run_choice` 分支不一致 | [verify-menu](../tests/VERIFY.md#verify-menu) |

## C1 单向依赖，不得反向

**分层与方向**

```
infra(0) / llm(0)  →  core(1)  →  flows(2)  →  main_cli / main_web(3)
```

| 层 | 包 | 可以依赖 |
| --- | --- | --- |
| 0 | `infra`、`llm` | 谁都不依赖（只用标准库或第三方库） |
| 1 | `core` | 第 0 层（实际只用到 `infra.io`） |
| 2 | `flows` | 第 0、1 层 + `FLOWS_WHITELIST` 里的同层模块 |
| 3 | `main_cli.py`、`main_web.py` | 任意层 |

- **C1.1** 只能依赖同层或更低层；高层被低层 import 即违规。
- **C1.2** `llm` 与 `infra` 互不依赖：`llm` 不发业务 JSON、`infra` 不调模型。两者的默认配置值是**两份人工同步的常量**（`llm/client.py` 与 `infra/config.py`），改一处必须改另一处。
- **C1.3** `flows` 同层横向依赖必须登记在 `tests/integration/contracts/test_verify_layers.py` 的 `FLOWS_WHITELIST`，并在注释里写明理由。现有七条：`flows.story → flows.rank`、`flows.story → flows.dictation`、`flows.story` / `flows.rank` / `flows.ocr` / `flows.dictation` / `flows.writing_picker` → `flows.json_retry`。**没登记就是违规**，不要靠“就这一次”绕过去。
- **C1.4** 包内导入一律相对导入（同层 `.schema`、跨包 `..core.schema`）；不写 `sys.path` 补丁，不写 `core.*` 这种顶层名字。
- **C1.5** `src/dev/` 不参与分层检查（脚本性质），但也别把业务逻辑写进去——验证完的逻辑要落到 `flows/` 或 `infra/`。
- **C1.6** “顺手 import 一下”不是理由：确需越层，先改分层设计（调层号或加白名单）并写清理由，再改代码。

**为什么**：分层是这套代码唯一的可维护性护栏。低层反向依赖高层会让导入成环、把模型调用带进纯逻辑（`core` 就再也测不了）、也让人无法判断一个改动的影响面。

**违规长什么样**

```python
# core/store.py 里出现这行 → C1 违规
from ..flows.rank import score_items        # 第 1 层反向依赖第 2 层
```

**怎么判、怎么改**

```powershell
pytest tests/integration/contracts/test_verify_layers.py     # 报错会直接列出 `模块 → 目标（反向：第 X 层依赖第 Y 层）`
```

要么把依赖删掉（把参数从调用方传进来，像 `infra.cli.ask_story_count(limit)` 那样），要么把公共部分下沉到更低层，要么在 `FLOWS_WHITELIST` 登记并说明理由。

## C2 公开接口与下划线私有

- **C2.1** 每个模块（含 `__init__.py`、两个入口、`dev/` 脚本）都必须用**字面量列表**声明 `__all__`，且满足：无重复、不含下划线名称、不含不存在的名称（幽灵名）、模块自身定义的所有公开函数/类/常量都列进去。包 `__init__.py` 目前统一 `__all__ = []`，即“包本身不导出名称，按子模块导入”。
- **C2.2** 单下划线开头就是模块私有：`_WORKSPACE`、`_parse_score`、`_apply_settings`、`_client` 等。`__dunder__` 属于 Python 协议名，**不算私有**（否则 `__all__` 和 `__init__` 自己就没法用了）。
- **C2.3** 跨模块只能导入目标 `__all__` 里的公开名称；禁止导入私有名称、禁止 `from x import *`、禁止导入私有模块。
- **C2.4** `__all__` 的排序不强制（现状按“常量在前、函数在后、同类按字母序”分组），但**新增公开名必须同步写进 `__all__`**，否则测试直接失败。
- **C2.5** 测试允许调用私有名称（白盒测试是正当需求，`tests/` 不受 C2.3 限制），但**禁止为了测试而在生产代码里保留没人用的私有名**；测试改私有实现时要同步改测试，不要反过来用测试绑死实现细节。
- **C2.6** 私有是“模块内可见”，不是“类内可见”的替代品：类内部的辅助方法同样用下划线，`WebUI._build`、`WebUI._flush_log` 就是例子。

**为什么**：`__all__` 是模块对外的唯一合同，下划线是“这里可以随便改”的标记。有了这两条，重构模块内部才不会牵连全仓。

**怎么判、怎么改**

```powershell
pytest tests/integration/contracts/test_verify_public_api.py   # 报错会列出模块名与具体违规名称
```

新增一个公开函数后忘了写 `__all__`：

```
src/core/select.py：公开定义未列入 __all__：select_items
```

补进 `__all__` 即可；如果它其实不该对外，就改名加下划线。

## C3 文档与代码对齐

**文档分工**（一份信息只放一处，其他地方只链接、不复述）

| 文档 | 写什么 | 不写什么 |
| --- | --- | --- |
| `src/<包>/README.md`（含 [src 总览](../src/README.md) 与 [dev](../src/dev/README.md)，共 6 份） | 本包的定位、模块清单、公开接口、逐模块要点、边界、相关测试 | 不写业务流程教程、不写使用步骤 |
| 模块 docstring | 一句话职责（“做什么、返回什么”） | 不写长篇实现细节，细节下沉到包 README |
| [开发者手册](DEVELOPER.md) | 架构总览、模块地图（只到大纲）、数据契约、决策索引、并发参数、扩展指南、已知边界 | 不重复包 README 的逐模块细节、不复述决策取舍过程、不重复测试清单与命令 |
| [项目规范](CONVENTIONS.md)（本文） | 硬约束与判定方式 | 不写模块怎么用 |
| [用户手册](USER.md) | 安装、启动、菜单项、产物、常见问题 | 不写内部实现 |
| [测试指南](../tests/README.md) | 测试分层、公开/私有测试约定、夹具、断言原则、逐文件清单与常用命令 | 不写业务实现 |
| [门禁体系](VERIFY.md) 与 [门禁清单](../tests/VERIFY.md) | 门禁的约定、新增流程与逐条清单 | 不重复规范条文 |
| [决策记录](decision/README.md) | 设计决策的背景、选项、决定、后果与验证 | 不复制规范条文与使用步骤 |
| [AGENTS.md](../AGENTS.md) | agent 常驻命令、必读顺序与事实归属入口 | 不写细节，只链接 |

- **C3.1** 每个包目录（`src/` 及其下一级目录）必须有 `README.md`，作为该包细节的唯一出口。
- **C3.2** 每个模块必须有非空模块 docstring，一句话说清职责；职责以 docstring 为唯一权威，`src/README.md` 与各包 README 的“模块一览”表里的职责列只是索引摘要，**改职责先改 docstring，再同步摘要**。
- **C3.3** 每个模块都必须在所属包的 README 里被提到（按文件名 `paths.py` 或 `infra/paths.py` 出现即可），不允许“代码里有、文档里查不到”的孤儿模块。
- **C3.4** `docs/DEVELOPER.md` 的 §2 只保留模块地图大纲，细节一律链到对应包 README；不要把 README 的内容再抄回来。
- **C3.5** 文档里用反引号引用的**路径、模块名、公开名称必须真实存在**；写错的引用会被测试直接拦下。检查范围包括 `docs/` 下文档、各包 README、`AGENTS.md`、`tests/README.md` 与 `tests/VERIFY.md`。
- **C3.6** `docs/` 顶层每篇文档都要登记在 [docs/README.md](README.md) 的导航表里；`docs/decision/` 下的决策文档登记在 [docs/decision/README.md](decision/README.md) 的索引里，`docs/README.md` 只链接决策目录入口；文档间的相对链接必须能打开（含 `#锚点`）。
- **C3.7** 改动的提交里，代码与文档必须一起改：改公开名 → `__all__` + docstring + 包 README；改分层 → 开发者手册 §1/§2 与本规范 C1；改数据契约 → 开发者手册 §3 与提示词说明。**接口改了文档没改，视为改动未完成。**
- **C3.8** 文档只写**当前状态**：不保留“下一步计划”“覆盖率已推进到多少”这类会过期的进度叙述；设计取舍的历史写进 [决策记录](decision/README.md)，过期的进度与数字直接删除。

**怎么判**

```powershell
pytest tests/integration/contracts/test_verify_docs.py
```

报错会指出哪个文件、哪一行、哪个引用不存在（或者是哪个模块没被 README 提到）。

## C4 测试、覆盖率与类型检查

测试分层、子目录划分、夹具、断言原则与逐文件清单以 [tests/README.md](../tests/README.md) 为权威；这里只保留必须遵守的规范条目与判定方式。

- **C4.1** 用例必须放在对应目录、只带对应 marker；漏标或放错目录在收集阶段就报错（`--strict-markers` + `conftest.py` 校验）。分层与目录规则见 [tests/README.md §1](../tests/README.md#1-分层与判定)。
- **C4.2** 默认离线测试**不联网、不需要 API Key**；模型调用用 stub/mock 隔离。细则见 [tests/README.md §1](../tests/README.md#1-分层与判定)。
- **C4.3** 新增功能必须有测试；修 bug 先补一条能复现的失败用例；真实调模型的回归放 `tests/live` 或 `src/dev/`，不进默认测试。用例放置见 [tests/README.md §6](../tests/README.md#6-新增与修改测试)。
- **C4.4** 覆盖率按 `.coveragerc` 的口径统计：`source = src`，`omit` 掉 `dev/*`、`main_cli.py`、`main_web.py`、`infra/pdf.py`。理由见表下“豁免”。
- **C4.5** 覆盖率是**棘轮**：`fail_under` 是底线，只能往上抬。当前实测 **95.65%**（1355 语句、漏 59），底线设在 **94%**；把覆盖率提上去之后，请同步把 `fail_under` 调到新的实测值减一，别让底线长期滞后。
- **C4.6** 覆盖率需在提交前本地执行 `pytest --cov`（CI 尚未接入）；跌破 `fail_under` 会直接失败，别只看 `pytest` 是否绿。
- **C4.7** 静态类型检查由 mypy 守住：`python -m mypy`（配置在 `mypy.ini`，`files = src`，目标 Python 3.11）必须 **0 报错**，提交前本地执行。
  - 新增或改动的函数要带完整参数与返回注解；`check_untyped_defs` 已开启，没写注解的函数体也会被检查。
  - `# type: ignore[...]` 只允许用在确实要与第三方 SDK 联合类型拉开距离的地方，必须带错误码（如 `[call-overload]`、`[arg-type]`）并写清原因；能用具体类型解决的不许用 ignore 糊。
  - `openai` / `nicegui` / `pdfpecker` 不随测试依赖安装，`mypy.ini` 对这三个模块设了 `ignore_missing_imports`；因此**装与不装运行时依赖两种环境都要零报错**（已实测四种组合：openai 装／不装 × nicegui、pdfpecker 装／不装）。不要为了过检查去改依赖清单。
  - 现状：31 个源文件 0 报错，没有 `disallow_untyped_defs` 这类更严的开关；想加更严的检查请先在 C6 里提规则，再改配置。
- **C4.8** 公开测试只通过 `__all__` 公开名称断言行为，不得导入、访问或打桩 `src` 的下划线成员；白盒验证放 `*_private.py`。细则与唯一例外见 [tests/README.md §2](../tests/README.md#2-公开测试与私有测试)。
- **C4.9** 测试文件清单以 [tests/README.md 第 5 节](../tests/README.md#5-测试文件清单) 为权威：新增/改名/删除测试文件必须同步更新。
- **C4.10** 测试目录结构以 [tests/README.md §1 子目录划分](../tests/README.md#子目录划分) 为准：测试文件不得散放在分层根目录，新增/改名子目录前先改规则与契约测试。

**当前基线**

| 范围 | 语句 | 覆盖率 | 说明 |
| --- | --- | --- | --- |
| `core` | 125 | 98% | 仅 `store.py` 个别跳过分支未覆盖 |
| `infra`（不含 `pdf.py`） | 533 | 98% | 缺口集中在 `log.py` 的 Web 日志/异常分支与 `config.py` 少量错误分支 |
| `flows` | 604 | 93% | `json_retry`、`dictation`、`writing_picker` 100%；`ocr` 83%、`rank` 84%、`story` 96% |
| `llm` | 92 | 93% | `prompts` 100%；`client.py` 的请求构造只在 stub 下走到开头 |
| 合计（统计口径内） | 1355 | 95.65% | 全仓口径（含入口与 `dev/`）低于此值，被 UI 回调与脚本拉低 |

**豁免清单**（这些文件不进覆盖率分母，但豁免不等于可以不测）

| 豁免对象 | 理由 |
| --- | --- |
| `src/dev/*` | 手动调试脚本，本身就要真 Key 跑，输出靠人看 |
| `src/main_cli.py` | 交互式菜单循环，输入靠 `input()` 拼装，行为由 `tests/integration/contracts/test_verify_menu.py` 守同步 |
| `src/main_web.py` | NiceGUI 事件回调与页面构建，脱离浏览器无法驱动 |
| `src/infra/pdf.py` | 依赖 `pdfpecker`，且按设计在函数内懒加载，离线环境不保证安装 |

**不要**为了提高覆盖率数字去写只走一遍赋值语句的空壳用例；缺口分布看上面的基线表，具体行用 `pytest --cov --cov-report=term-missing` 查。

```powershell
pytest --cov                        # 离线测试 + 覆盖率，跌破 fail_under 直接失败
pytest --cov --cov-report=term-missing   # 看哪些行没覆盖
python -m mypy                     # 类型检查，输出 Success 才算过
```

## C5 提交前自检

改动最后一次提交前，逐条确认：

1. `pytest` 全绿（默认离线测试，不含 `live`）。
2. `pytest --cov` 不低于 94%，且没有为凑数字写空壳用例。
3. `python -m mypy` 零报错；新加的 `# type: ignore` 都带错误码与原因，新函数没有漏注解。
4. 新增/改名的公开名称已进 `__all__`，私有名称以下划线开头。
5. 没引入反向依赖；若动了 `flows` 横向依赖，已登记 `FLOWS_WHITELIST` 并写理由。
6. 改到的模块：docstring 一句话职责仍然准确；所属包 README 的模块表与要点已同步；`docs/DEVELOPER.md` 若涉及架构/契约/参数已同步；有取舍的长期决定已写进 `docs/decision/`，其他文档只链接。
7. 新增文档已登记进 `docs/README.md` 导航表，决策文档已登记进 `docs/decision/README.md` 索引；新增/改名/删除测试文件已同步 `tests/README.md` 清单；新增/修改门禁已同步 `tests/VERIFY.md` 与本规范“守护”列；`pytest tests/integration/contracts/test_verify_docs.py` 与 `test_verify_test_hygiene.py` 通过。
8. 提示词或数据字段有变动时，`core/schema.py`、`llm/prompts.py`、用户手册三处一致。
9. 文件首行是 `# Copyright (C) 2026 Mason 朱懿`；docstring 与注释用中文，注释讲“为什么”不复述代码。
10. 新增或改动的 `except` 块没有无说明的 `pass`/`...`；确需忽略的异常已命名并写明为什么安全（见 C7）。
11. 改了菜单项：`MENU`、`CHOICES` 与 `run_choice` 三处已同步（见 C8）。

## C6 规范自身的修改

- 新增规则必须同时回答三件事：**违反时长什么样、怎么判定（测试或人工评审）、违反了怎么改**。答不上就别加。
- 规则编号（C1–C8）不复用、不跳号重排；删规则就留空号并在提交信息里说明。
- 规范与代码冲突时，二者必须在一个提交里对齐：要么改代码，要么先改规范并写明理由，不允许文档写一套、代码跑一套。
- 本规范由 `tests/integration/contracts/test_verify_docs.py` 守住“文档与代码不自相矛盾”的部分；分层、接口、测试分层的判定在各自的契约测试里。新增或修改规则时，同步更新“守护”列到 [tests/VERIFY.md](../tests/VERIFY.md) 对应小节，并在该清单登记门禁。

## C7 错误处理

- **C7.1** 禁止无说明地吞异常：`except` 块不得只写 `pass` 或 `...`；确实可以安全忽略的（例如日志处理器自身关闭失败）必须写 `except 具体异常 as exc:`，并用注释说明为什么忽略不会掩盖业务问题。
- **C7.2** 其余异常要么记录日志（带上下文与堆栈）、要么转换成面向用户的提示、要么继续抛出；不要用裸 `except:`。
- **C7.3** 这条规则由人工评审守护：提交前按 C5 第 10 条检查新增或改动的 `except` 块。

**为什么**：静默失败在用户那里表现为“没反应”，日志里也查不到原因；宁可多一行有理由的忽略，也不要无说明的 `pass`。

## C8 菜单选项同步

- **C8.1** `main_cli.MENU` 文案里的编号、`CHOICES` 集合与 `run_choice` 的 `choice == "N"` 分支必须一致；新增、删除或改编号时三处同一次改完。
- **C8.2** 选项 `0` 只用于退出，不进 `CHOICES`；每个非 0 选项在三处都有对应项。
- **C8.3** 由 `tests/integration/contracts/test_verify_menu.py` 守护，负向对照覆盖编号与分支不一致。

**为什么**：菜单是命令行唯一入口，三处任意一处漏改都会让选项“看得见选不到”或“选得到没实现”，而交互循环本身很难被单元测试覆盖。
