# 测试指南（tests/README）

> 返回：[开发者手册 · 自动化测试](../docs/DEVELOPER.md#62-自动化测试默认不需要-api-key)｜相关规范：[项目规范 · C4 测试、覆盖率与类型检查](../docs/CONVENTIONS.md#c4-测试覆盖率与类型检查)｜[src 总览](../src/README.md)

本文件是测试的**权威清单与约定**：分层判定、公开/私有测试划分、夹具与全局状态、逐文件覆盖内容、新增用例要求都以这里为准（verify 门禁的检查内容见 [VERIFY.md](VERIFY.md)）。`docs/DEVELOPER.md` 只保留测试入口链接。

## 1. 分层与判定

测试按依赖隔离度与用例间是否互相影响拆成三个目录，目录名与 marker 必须一致（`tests/conftest.py` 在收集阶段强制校验，漏标或放错目录直接报错）：

| 目录 | marker | 判定 | 运行方式 |
| --- | --- | --- | --- |
| `tests/unit/` | `unit` | 只验证单个模块行为；模型、HTTP、`input` 等外部依赖全用 monkeypatch/stub/mock 隔离，数据用 `tmp_path` 或夹具自建，用例互不影响、与执行顺序无关 | `pytest -m unit` |
| `tests/integration/` | `integration` | 跨模块协作链路与仓库级契约：真实落盘、导入链、依赖分层、`__all__`、文档对齐、菜单同步、测试卫生契约 | `pytest -m integration` |
| `tests/live/` | `live` | 真实配置访问模型服务，会消耗额度；不进 `testpaths`，未显式指定时收集阶段直接跳过 | `pytest tests/live` |

- 离线测试（unit + integration）**不联网、不需要 API Key**，缺 `openai` / `nicegui` 时由 `tests/conftest.py` 注入 stub。
- `pytest.ini` 开启 `--strict-markers`；每个用例必须只带与所在目录一致的 marker。
- 真实模型输出的回归样本放在 `tests/fixtures/`，由 `tests/integration/flows/test_model_chain.py` 驱动，样本说明见 [tests/fixtures/README.md](fixtures/README.md)。

### 子目录划分

在三个分层目录内部，再按被测对象分子目录；文件不允许直接放在 `tests/unit/` 或 `tests/integration/` 根下，新建或改名子目录会被契约测试直接拦下。

| 目录 | 子目录 | 放什么 |
| --- | --- | --- |
| `tests/unit/` | `core/` `flows/` `infra/` `llm/` `dev/` | 与 `src` 的五个包一一对应：一个模块的单元测试放进它所属包的子目录 |
| `tests/integration/` | `contracts/` | 全仓库契约：导入链、依赖分层、`__all__`、文档对齐、菜单同步、测试卫生 |
| `tests/integration/` | `flows/` | 业务流程链路：OCR、故事、默写、写作整理、日志上下文、真实样本回归 |
| `tests/integration/` | `app/` | 入口与配置装配：工作目录配置校验、命令行与 Web 的工作目录设置、Web 日志 |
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

持续集成（GitHub Actions，见 [门禁清单 · CI 自动执行](VERIFY.md#ci-自动执行)）在任意分支 push 与 PR 时于 Python 3.11 上只安装 `src/requirements-dev.txt`，运行 `python -m pytest --cov` 与 `python -m mypy`；不跑 `tests/live`，也不安装 `src/requirements.txt` 的运行时依赖。

## 2. 公开测试与私有测试

- **公开测试**（`test_*.py`）：只通过模块 `__all__` 导出的公开名称观察行为，不访问 `src` 模块的下划线成员，不 monkeypatch 私有实现。
- **私有测试**（`*_private.py`）：需要直接调用下划线函数、断言/修改私有模块状态或打桩私有成员时，单独放在同名 `*_private.py` 文件里；目录与 marker 规则不变。
- 这条规则由 `tests/integration/contracts/test_verify_test_hygiene.py` 扫描 AST 强制执行；**唯一例外**是 `tests/conftest.py` 的全局状态复原夹具。
- 行为不变时优先改公开测试走公开入口；确实只能白盒验证的，再放到 `*_private.py`。

## 3. 夹具与全局状态

`tests/conftest.py` 在导入阶段注入 `openai` / `nicegui` stub 并一次性导入全部业务模块与两个入口，提供以下隔离：

| 名称 | 作用域 | 说明 |
| --- | --- | --- |
| `modules` | session | 已导入的业务模块集合；请求它表示「全模块导入完成」，供导入链测试断言 `pdfpecker` 未被提前加载 |
| `workspace` | function | 在 `tmp_path` 下建好 `images/`、`data/`、`output/md/`、`output/pdf/` 并设为全局工作目录，用例结束后还原 |
| `_restore_prompts` | function（autouse） | 每个用例结束后把提示词恢复为内置文本，避免覆盖残留 |
| `_reset_logging` | function（autouse） | 每个用例结束后还原全局 logging 处理器、级别与 `main_web` 日志缓存 |
| `live_settings` | session（仅 `tests/live`） | 读取真实配置并应用到 `llm.client`，缺 Key 或配置非法时直接失败并给出配置路径 |

环境变量类隔离（如 `GEH_LOG_LEVEL`、`DEEPSEEK_API_KEY`）一律用 pytest 的 `monkeypatch` 按用例处理。

## 4. 断言原则

- **断言行为与契约**：返回值、落盘内容、调用次数与顺序、异常类型、日志级别/记录字段、任务上下文前缀；不整句断言中文日志、提示词规则句或 UI 提示语。
- **提示词**：只断言程序行为——名单只进 user 消息、system 文本保持固定、自定义占位符兼容、随机抽样参数正确；文案质量靠人工评审与样本回归（`tests/fixtures/`）。
- **日志/通知**：优先断言 `caplog.records` 的 `levelno`、logger 名或 `record.args` 里的数据；面向用户的提示只保留极少数冒烟断言。
- **随机性**：需要确定结果时固定随机源，不靠运气或 `sleep` 等结果。
- **门禁自身要有负向对照**：每个扫描型 verify 门禁都要在临时目录构造一条违规，证明违规真的会被抓出来，约定见 [门禁体系 · 门禁的边界](../docs/VERIFY.md#门禁的边界)。

## 5. 测试文件清单

新增、删除或重命名测试文件时必须同步本表；`tests/integration/contracts/test_verify_test_hygiene.py` 会检查 `tests/unit/` 与 `tests/integration/` 下的每个 `test_*.py`（含子目录）都出现在本文件里，并校验子目录与分层/包名的对应关系。

### 5.1 `tests/unit/`：公开测试

| 测试文件 | 覆盖内容 |
| --- | --- |
| `tests/unit/core/test_schema.py` | 键名常量、`new_item` 初始值、`has_score` / `has_tag`、`normalize_tag`、`loads_object` |
| `tests/unit/core/test_render.py` | 渲染行格式、词汇表四列表格与转义、故事末尾词汇表追加/剥离及非表格文本保护 |
| `tests/unit/core/test_select.py` | 高分取 N、按分数概率抽样与全 0 分退化 |
| `tests/unit/core/test_store.py` | `load_items` / `save_items` 往返、`load_library` 跳过坏文件、`flatten_library`、`clear_scores` / `clear_tags` |
| `tests/unit/flows/test_rank.py` | 跨文件汇总打分与写回、全局分组、已打分跳过、空目录 |
| `tests/unit/flows/test_json_retry.py` | 首次合格不重试、条数/结构/en 不符追问重发、parse 异常重试、耗尽报错、空回答不追加 assistant |
| `tests/unit/flows/test_dictation_blanks.py` | `add_blanks` 追加序号与横线 |
| `tests/unit/flows/test_writing_picker.py` | 按页打标签的请求、重试与写回；两列 md 分组、转义、去重与 md/PDF 落盘 |
| `tests/unit/infra/test_paths.py` | `unique_path`、工作目录沙箱与校验、建目录、`item_json_path` / `vocab_json_path` |
| `tests/unit/infra/test_io.py` | `get_file_object`、图片查找与复制、json 查找、`find_latest_md` 边界 |
| `tests/unit/infra/test_pdf.py` | `md_to_pdf` 输出与样式（writing 完整样式、story 仅表格样式）、批量转换与跳过已存在、合并排序/跳过历史合并/不覆盖 |
| `tests/unit/infra/test_config.py` | 模板生成与拒绝覆盖、配置解析与报错、空值合并与向上查找、Key 判定、引导文案 |
| `tests/unit/infra/test_cli.py` | 数字归一化、正整数与 yes/no 校验、篇数二次确认 |
| `tests/unit/infra/test_preflight.py` | 依赖检查、传递依赖、失败退出 |
| `tests/unit/infra/test_log.py` | 级别与环境变量、stdout/stderr 分流、文件轮转与降级、切换目录、任务上下文 |
| `tests/unit/llm/test_prompts.py` | 提示词覆盖与复原、`STORY_VOCAB_PROMPT` 不可配置、人名抽样与注入、占位符兼容 |

### 5.2 `tests/unit/`：私有测试（白盒）

| 测试文件 | 覆盖内容 |
| --- | --- |
| `tests/unit/flows/test_rank_private.py` | `_parse_score` 归一化与无法解析报错 |
| `tests/unit/flows/test_writing_picker_private.py` | `_parse_tag` 合法值与非法值 |
| `tests/unit/flows/test_dictation_blanks_private.py` | `_blank_length` 忽略空白与最小长度 |
| `tests/unit/flows/test_dictation_zh_private.py` | `_build_mapping`、`_bold_entries`、`_add_zh_blanks`、`_load_vocab_zh` 复用与回退 |
| `tests/unit/flows/test_story_private.py` | `_parse_vocab` 保留 en/zh 并一次汇总全部问题 |
| `tests/unit/infra/test_config_private.py` | `_normalize_base_url` 拒绝非法值与补末尾斜杠 |
| `tests/unit/infra/test_log_private.py` | 调整 `_MAX_BYTES` / `_BACKUP_COUNT` 验证轮转与备份上限 |
| `tests/unit/infra/test_paths_private.py` | `_WORKSPACE` 未配置时 `is_in_workspace` 判定 |
| `tests/unit/infra/test_io_private.py` | `_WORKSPACE` 未配置或目录不存在时 `find_latest_md` 返回空 |
| `tests/unit/infra/test_pdf_private.py` | `_WORKSPACE` 指向不存在目录时批量转换返回空 |
| `tests/unit/dev/test_dev_dsocr_private.py` | `src.dev.dsocr` 的 `_resolve_image` 参数优先级、环境变量回退与非法参数退出 |

### 5.3 `tests/integration/contracts/`：仓库契约与 verify 门禁

每个门禁的检查内容、守护规范与运行方式只维护在 [VERIFY.md](VERIFY.md)，这里只列测试文件：

- `tests/integration/contracts/test_verify_import_chain.py`
- `tests/integration/contracts/test_verify_layers.py`
- `tests/integration/contracts/test_verify_public_api.py`
- `tests/integration/contracts/test_verify_docs.py`
- `tests/integration/contracts/test_verify_menu.py`
- `tests/integration/contracts/test_verify_test_hygiene.py`

### 5.4 `tests/integration/flows/`：业务流程链路

| 测试文件 | 覆盖内容 |
| --- | --- |
| `tests/integration/flows/test_ocr_flow.py` | 空目录不发请求、同名 json 跳过、同名不同后缀追加序号、单张失败不拖累其它 |
| `tests/integration/flows/test_story_flow.py` | 跨文件取词与抽词；人名只交 6 个；词汇清单落盘并追加词汇表到故事末尾、不匹配追问重发、多处问题一次说全、耗尽保留故事原样、无加粗不追加表格 |
| `tests/integration/flows/test_dictation_flows.py` | `dictation` 落盘不覆盖并移除故事词汇表；`dictation_zh` 移除词汇表后复用 `.vocab.json` 或回退翻译；缺文件/无加粗报错 |
| `tests/integration/flows/test_writing_picker_flow.py` | 按页写回标签、只发 en/zh、丢弃词条记 unimportant、两列 md/PDF 落盘与重跑不重复请求 |
| `tests/integration/flows/test_logging_flow.py` | 各流程任务上下文前缀写入日志文件，PDF 失败记录异常 |
| `tests/integration/flows/test_model_chain.py` | 用 `tests/fixtures` 真实模型返回驱动 OCR、打分、写故事与词汇清单（含故事末尾词汇表）、默写与中文默写（含坏回复重发） |

### 5.5 `tests/integration/app/`：入口与配置装配

| 测试文件 | 覆盖内容 |
| --- | --- |
| `tests/integration/app/test_entry_smoke.py` | 子进程按文档命令启动两个入口，验证 `__main__` 守卫、依赖预检、菜单退出与页面注册 |
| `tests/integration/app/test_workspace_config.py` | 工作目录配置校验链路：是否建模板、已有配置不改动、各类失败结果 |
| `tests/integration/app/test_workspace_setup.py` | 命令行工作目录设置：已有 `images` 不再询问、缺 `images` 时询问来源并复制、失败重输且不切换目录 |
| `tests/integration/app/test_workspace_setup_private.py` | Web 工作目录设置：复制失败与成功时的 busy 状态、通知、是否切换目录与应用配置 |
| `tests/integration/app/test_web_logging_private.py` | `main_web` 的 `_WebLogHandler` 格式化、重复挂载不叠加、异常堆栈只进 Web 日志 |

### 5.6 `tests/integration/llm/`：模型客户端白盒

| 测试文件 | 覆盖内容 |
| --- | --- |
| `tests/integration/llm/test_client_logging_private.py` | 用量/推理摘要/截断/请求失败记录的结构字段，配置更新日志不泄露 API Key |

### 5.7 `tests/live/`

| 测试文件 | 覆盖内容 |
| --- | --- |
| `tests/live/test_live_api.py` | 用真实配置调用 `/models` 校验 API Key 可用（不消耗 token） |

## 6. 新增与修改测试

- 新功能必须带测试；修 bug 先补一条能复现失败的用例，再修代码；放哪个目录按第 1 节判定。
- 新增测试文件放进对应子目录，并立刻更新第 5 节清单（`test_verify_test_hygiene.py` 会校验清单同步）；公开测试不得碰 `src` 私有成员（第 2 节）。
- 测试只断言行为与契约：改提示词或日志文案不必改整句断言；确实改了行为契约时同步断言并在提交信息里说明。
- 提交前执行 `pytest`、`pytest --cov` 与 `python -m mypy`（命令见第 1 节；覆盖率口径见 [项目规范 C4](../docs/CONVENTIONS.md#c4-测试覆盖率与类型检查)）。
