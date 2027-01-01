# 测试指南（tests/README）

> 返回：[开发者手册 · 自动化测试](../docs/DEVELOPER.md#62-自动化测试默认不需要-api-key)｜相关规范：[项目规范 · C2 测试规范](../docs/CONVENTIONS.md#c2-测试规范)｜[src 总览](../src/README.md)

本文件是测试约定与分层规则的权威入口：分层判定、公开/私有测试划分、夹具与全局状态、断言原则、新增用例要求都以这里为准（门禁与 CI 见 [VERIFY.md](VERIFY.md)）。

## 1. 分层与判定

测试按依赖隔离度与用例间是否互相影响拆成三个目录，目录名与 marker 必须一致（`tests/conftest.py` 在收集阶段强制校验，漏标或放错目录直接报错）：

| 目录 | marker | 判定 | 运行方式 |
| --- | --- | --- | --- |
| `tests/unit/` | `unit` | 只验证单个模块行为；模型、HTTP、`input` 等外部依赖全用 monkeypatch/stub/mock 隔离，数据用 `tmp_path` 或夹具自建，用例互不影响、与执行顺序无关 | `pytest -m unit` |
| `tests/integration/` | `integration` | 跨模块协作链路与仓库级契约：真实落盘、导入链、依赖分层、`__all__`、文档对齐、函数 docstring 规范、菜单同步、测试卫生契约 | `pytest -m integration` |
| `tests/live/` | `live` | 真实配置访问模型服务，会消耗额度；不进 `testpaths`，未显式指定时收集阶段直接跳过 | `pytest tests/live` |

- 离线测试（unit + integration）**不联网、不需要 API Key**，缺 `openai` 时由 `tests/conftest.py` 注入 stub。
- `pytest.ini` 开启 `--strict-markers`；每个用例必须只带与所在目录一致的 marker。
- 真实模型输出的回归样本放在 `tests/fixtures/`，由 `tests/integration/flows/test_model_chain.py` 驱动，样本说明见 [tests/fixtures/README.md](fixtures/README.md)。

### 子目录划分

在三个分层目录内部，再按被测对象分子目录；文件不允许直接放在 `tests/unit/` 或 `tests/integration/` 根下，新建或改名子目录会被契约测试直接拦下。

| 目录 | 子目录 | 放什么 |
| --- | --- | --- |
| `tests/unit/` | `core/` `flows/` `infra/` `llm/` `dev/` | 与 `src` 的五个包一一对应：一个模块的单元测试放进它所属包的子目录 |
| `tests/integration/` | `contracts/` | 全仓库契约：导入链、依赖分层、`__all__`、文档对齐、函数 docstring 规范、菜单同步、测试卫生 |
| `tests/integration/` | `flows/` | 业务流程链路：OCR、故事、默写、写作整理、日志上下文、真实样本回归 |
| `tests/integration/` | `app/` | 入口与配置装配：工作目录配置校验与命令行工作目录设置、入口冒烟 |
| `tests/integration/` | `llm/` | 模型客户端白盒日志 |

### 常用命令

```powershell
pytest                                   # 默认离线测试（unit + integration）
pytest -m unit                           # 只跑单元测试
pytest -m integration                    # 只跑集成测试
pytest tests/unit/infra/test_config.py   # 单文件、单用例可单独运行
pytest tests/live                        # 在线测试（需真实 API Key，人工按需运行）
pytest --cov                             # 覆盖率，跌破 .coveragerc 的 fail_under 失败
python -m mypy                           # 类型检查，配置在 mypy.ini，必须 0 报错
```

CI 运行方式与分支保护见 [门禁清单 · CI 自动执行](VERIFY.md#ci-自动执行)。

## 2. 公开测试与私有测试

- **公开测试**（`test_*.py`）：只通过模块 `__all__` 导出的公开名称观察行为，不访问 `src` 模块的下划线成员，不 monkeypatch 私有实现。
- **私有测试**（`*_private.py`）：需要直接调用下划线函数、断言/修改私有模块状态或打桩私有成员时，单独放在同名 `*_private.py` 文件里；目录与 marker 规则不变。
- 这条规则由 `tests/integration/contracts/test_verify_test_hygiene.py` 扫描 AST 强制执行；**唯一例外**是 `tests/conftest.py` 的全局状态复原夹具。
- 行为不变时优先改公开测试走公开入口；确实只能白盒验证的，再放到 `*_private.py`。

## 3. 夹具与全局状态

`tests/conftest.py` 在导入阶段注入 `openai` stub 并一次性导入全部业务模块与入口，提供以下隔离：

| 名称 | 作用域 | 说明 |
| --- | --- | --- |
| `modules` | session | 已导入的业务模块集合；请求它表示「全模块导入完成」，供导入链测试断言 `pdfpecker` 未被提前加载 |
| `workspace` | function | 在 `tmp_path` 下建好 `data/source/`、`data/json/`、`data/stories/`、`data/logs/`、`output/md/`、`output/pdf/` 并设为全局工作目录，用例结束后还原 |
| `_restore_prompts` | function（autouse） | 每个用例结束后把提示词恢复为内置文本，避免覆盖残留 |
| `_reset_logging` | function（autouse） | 每个用例结束后还原全局 logging 处理器与级别，关闭已挂载的文件日志处理器 |
| `live_settings` | session（仅 `tests/live`） | 读取真实配置并应用到 `llm.client`，缺 Key 或配置非法时直接失败并给出配置路径 |

环境变量类隔离（如 `GEH_LOG_LEVEL`、`DEEPSEEK_API_KEY`）一律用 pytest 的 `monkeypatch` 按用例处理。

## 4. 断言原则

- **断言行为与契约**：返回值、落盘内容、调用次数与顺序、异常类型、日志级别/记录字段、任务上下文前缀；不整句断言中文日志、提示词规则句或 UI 提示语。
- **提示词**：只断言程序行为——名单只进 user 消息、system 文本保持固定、自定义占位符兼容、随机抽样参数正确；文案质量靠人工评审与样本回归（`tests/fixtures/`）。
- **日志/通知**：优先断言 `caplog.records` 的 `levelno`、logger 名或 `record.args` 里的数据；面向用户的提示只保留极少数冒烟断言。
- **随机性**：需要确定结果时固定随机源，不靠运气或 `sleep` 等结果。
- **门禁自身要有负向对照**：每个扫描型 verify 门禁都要在临时目录构造一条违规，证明违规真的会被抓出来，约定见 [门禁清单 · 门禁的边界](VERIFY.md#门禁的边界)。

## 5. 测试目录与发现

测试文件按第 1 节目录规则放置，文件名 `test_*.py`（白盒测试 `*_private.py`）；完整清单以目录为准：`git ls-files "tests/**/test_*.py"` 可列出全部测试文件（含 `tests/live`），`pytest --collect-only -q` 只列本次收集到的用例（默认不含 `tests/live`），不再维护逐文件登记表。

## 6. 新增与修改测试

- 新功能必须带测试；修 bug 先补一条能复现失败的用例，再修代码；放哪个目录按第 1 节判定。
- 新增测试文件直接放进对应子目录（第 1 节）；公开测试不得碰 `src` 私有成员（第 2 节）。
- 测试只断言行为与契约：改提示词或日志文案不必改整句断言；确实改了行为契约时同步断言并在提交信息里说明。
- 提交前执行 `pytest`、`pytest --cov` 与 `python -m mypy`（命令见第 1 节；覆盖率口径见 [项目规范 C2](../docs/CONVENTIONS.md#c2-测试规范)）。
