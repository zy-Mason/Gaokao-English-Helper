# 测试指南（tests/README）

> 返回：[开发者手册 · 自动化测试](../docs/DEVELOPER.md#62-自动化测试默认不需要-api-key)｜相关规范：[项目规范 · C4 测试、覆盖率与类型检查](../docs/CONVENTIONS.md#c4-测试覆盖率与类型检查)｜[src 总览](../src/README.md)

本文件是测试的**权威清单与约定**：分层判定、公开/私有测试划分、夹具与全局状态、逐文件覆盖内容、新增用例要求都以这里为准。`docs/DEVELOPER.md` 只保留测试入口链接；逐条门禁清单见 [VERIFY.md](VERIFY.md)。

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

## 2. 公开测试与私有测试

- **公开测试**（`test_*.py`）：只通过模块 `__all__` 导出的公开名称（函数、常量、类）观察行为，不访问 `src` 模块的下划线成员，不 monkeypatch 私有实现。
- **私有测试**（`*_private.py`）：需要直接调用下划线函数（如 `_parse_score`、`_build_mapping`）、断言/修改私有模块状态（如 `paths._WORKSPACE`、`main_web._WEB_LOG_HANDLER`）或打桩私有成员时，单独放在同名 `*_private.py` 文件里；目录与 marker 规则不变。
- 这条规则由 `tests/integration/contracts/test_verify_test_hygiene.py` 扫描 AST 强制执行：公开测试里出现对 `src` 私有成员的导入、属性访问或 `monkeypatch.setattr` 会直接失败。
- **唯一例外**：`tests/conftest.py` 的全局状态复原夹具可以碰私有开关（提示词覆盖、日志配置、`main_web` 日志缓存等），因为那是测试基础设施的清理动作，不是产品行为断言。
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
- **提示词**：只断言程序行为——名单只进 user 消息、system 文本保持固定、整份名单不硬编码进模板、自定义覆盖的 `{names}` 占位符兼容、随机抽样参数正确；提示词文案质量靠人工评审与样本回归（`tests/fixtures/`），不写句子级断言。
- **日志/通知**：优先断言 `caplog.records` 的 `levelno`、logger 名或 `record.args` 里的数据；面向用户的提示只保留极少数冒烟断言。
- **随机性**：需要确定结果时固定随机源（如 `monkeypatch` 替换 `random.sample` / `random.shuffle`），不靠运气或 `sleep` 等结果。
- **门禁自身要有负向对照**：每个扫描型 verify 门禁都要在临时目录构造一条违规，证明“违规真的会被抓出来”，避免扫描路径或解析逻辑写错后门禁静默永远通过。

## 5. 测试文件清单

新增、删除或重命名测试文件时必须同步本表；`tests/integration/contracts/test_verify_test_hygiene.py` 会检查 `tests/unit/` 与 `tests/integration/` 下的每个 `test_*.py`（含子目录）都出现在本文件里，并校验子目录与分层/包名的对应关系。

### 5.1 `tests/unit/`：公开测试

| 测试文件 | 覆盖内容 |
| --- | --- |
| `tests/unit/core/test_schema.py` | 键名常量、`new_item` 初始值、`has_score` / `has_tag` 判定、`normalize_tag`、`loads_object` 容错 |
| `tests/unit/core/test_render.py` | 渲染行格式 |
| `tests/unit/core/test_select.py` | 高分取 N、按分数概率抽样、全 0 分退化、排序稳定性 |
| `tests/unit/core/test_store.py` | `load_items` / `save_items` 往返、`load_library` 分组与坏文件跳过、`flatten_library` 汇总、畸形词条库报错、`clear_scores` / `clear_tags` 目录级计数与空库边界 |
| `tests/unit/flows/test_rank.py` | 跨文件汇总打分与写回、全局 shuffle 分组、已打分跳过、空目录返回空 |
| `tests/unit/flows/test_json_retry.py` | 首次合格不重试、条数/结构/en 对应不符时接回同一对话追问重发、parse 异常重试、`expected=None` 不校验条数、尝试耗尽报 `ValueError`、空回答不追加 assistant 消息 |
| `tests/unit/flows/test_dictation_blanks.py` | `add_blanks` 追加序号与横线、横线长度随原文变化 |
| `tests/unit/flows/test_writing_picker.py` | 按页请求只发 en/zh、模型可乱序/丢弃词条、非法标签与越界 en/空 items 的追问重试、同 en 重复映射与冲突重试、标签写回与重跑跳过、单页失败/长度不符跳过、两列 md 分组/配对/转义/去重/empty 边界、md/PDF 落盘与附加样式 |
| `tests/unit/infra/test_paths.py` | `unique_path` 多级冲突、工作目录沙箱、`validate_workspace`（含 `images` 被文件占位）、`prepare_workspace` 建目录、`item_json_path` 映射、`ensure_in_workspace` |
| `tests/unit/infra/test_io.py` | `get_file_object` 自动建目录与追加写、`find_images` 后缀过滤、`copy_images` 只复制图片/失败不留半截/目标存在时合并、`find_json_files`、`find_latest_md` 边界（只扫 `output/md`、跳过默写版与整理/合并产物） |
| `tests/unit/infra/test_pdf.py` | `md_to_pdf` 输出到 `output/pdf`、附加样式表、`writing_` 前缀自动套用写作样式、`md_dir_to_pdf` 批量转换与跳过已存在 PDF、`md_dir_to_single_pdf` 合并排序/跳过历史合并产物/不覆盖旧合并文件/空目录边界 |
| `tests/unit/infra/test_config.py` | 模板字段与拒绝覆盖、配置解析与未知字段/类型报错、`model` 规范化、空值合并、向上查找配置、Key 判定（假 `urlopen` 覆盖 HTTP/网络分支）、引导文案生成 |
| `tests/unit/infra/test_cli.py` | 全角/上标数字归一化、正整数循环校验、yes/no 判定、故事篇数超并发上限二次确认 |
| `tests/unit/infra/test_preflight.py` | 依赖可导入性检查、传递依赖与导入失败报告、检查失败时退出并输出缺失项 |
| `tests/unit/infra/test_log.py` | 全局级别与环境变量、DEBUG 兼容开关与非法级别告警、界面文案走 stdout / 诊断日志走 stderr 分流、文件级别跟随、挂盘失败降级、切换工作目录、文件处理器自动配置与重建、任务上下文与异步任务隔离 |
| `tests/unit/llm/test_prompts.py` | 内置提示词非空、按 key 覆盖与复原、空白串不覆盖、未知键报错、人名候选池 17 个且不重复、名单只进 user 消息、自定义提示词占位符兼容 |

### 5.2 `tests/unit/`：私有测试（白盒）

| 测试文件 | 覆盖内容 |
| --- | --- |
| `tests/unit/flows/test_rank_private.py` | `_parse_score` 归一化到 1–10 与无法解析报错 |
| `tests/unit/flows/test_writing_picker_private.py` | `_parse_tag` 接受/规范化合法值与拒绝非法值 |
| `tests/unit/flows/test_dictation_blanks_private.py` | `_blank_length` 忽略空白与最小长度 |
| `tests/unit/flows/test_dictation_zh_private.py` | `_build_mapping` 顺序映射与缺译文报错、`_bold_entries` 按段落取上下文、`_add_zh_blanks` 逐处语境替换 |
| `tests/unit/infra/test_config_private.py` | `_normalize_base_url` 拒绝非法值与补末尾斜杠 |
| `tests/unit/infra/test_log_private.py` | 调整 `_MAX_BYTES` / `_BACKUP_COUNT` 验证轮转与备份份数上限 |
| `tests/unit/infra/test_paths_private.py` | 模拟 `_WORKSPACE` 未配置时 `is_in_workspace` 判定 |
| `tests/unit/infra/test_io_private.py` | 模拟 `_WORKSPACE` 未配置或目录不存在时 `find_latest_md` 返回空 |
| `tests/unit/infra/test_pdf_private.py` | 模拟 `_WORKSPACE` 指向不存在目录时批量转换返回空结果 |
| `tests/unit/dev/test_dev_dsocr_private.py` | `src.dev.dsocr` 的 `_resolve_image` 参数优先级、环境变量回退与非法参数退出 |

### 5.3 `tests/integration/contracts/`：仓库契约与 verify 门禁

逐条门禁的检查内容、守护规范与运行方式见 [VERIFY.md](VERIFY.md)。

| 测试文件 | 覆盖内容 |
| --- | --- |
| `tests/integration/contracts/test_verify_import_chain.py` | 四个业务包与两个入口可导入；导入全部模块后 `pdfpecker` 未被加载（懒加载契约） |
| `tests/integration/contracts/test_verify_layers.py` | 依赖只允许自下而上单向；`flows` 横向依赖必须在 `FLOWS_WHITELIST` 内；含反向依赖与未登记横向依赖的负向对照 |
| `tests/integration/contracts/test_verify_public_api.py` | 每个模块 `__all__` 完整且无重复/无私有名/无幽灵名；跨模块只导入公开名称，禁止私有名与星号导入；含缺 `__all__` 与导入私有名称的负向对照 |
| `tests/integration/contracts/test_verify_docs.py` | 包 README、模块 docstring、docs 导航、decision 目录索引、相对链接与锚点、反引号引用的路径与公开名真实存在（范围含 `AGENTS.md` 与 `tests/VERIFY.md`）；含缺 docstring、坏链接与错误引用的负向对照 |
| `tests/integration/contracts/test_verify_menu.py` | `MENU` 文案、`CHOICES` 集合、`run_choice` 分支三处同步；含编号与分支不一致的负向对照 |
| `tests/integration/contracts/test_verify_test_hygiene.py` | 公开测试不引用 `src` 私有成员；全部测试文件登记在 `tests/README.md`；`unit`/`integration` 子目录与包名、分组一一对应；含访问私有成员与导入私有名称的负向对照 |

### 5.4 `tests/integration/flows/`：业务流程链路

| 测试文件 | 覆盖内容 |
| --- | --- |
| `tests/integration/flows/test_ocr_flow.py` | 空图片目录不发请求；每张图片写同名 json；已存在跳过不调模型；同名不同后缀追加序号；单张失败不拖累其它 |
| `tests/integration/flows/test_story_flow.py` | 写故事汇总全部图片词条文件、高分取词与按概率抽词跨文件；每篇只把随机抽到的 6 个人名交给模型 |
| `tests/integration/flows/test_dictation_flows.py` | `dictation` 生成 `_dictation.md` 不覆盖原文件；`dictation_zh` 同段重复短语只请求一次、按段落翻译落盘并转 PDF；缺文件/无加粗报错 |
| `tests/integration/flows/test_writing_picker_flow.py` | 按页打标签写回 json、只发 en/zh、丢弃词条记 unimportant、两列 md/PDF 落盘与重跑不重复请求 |
| `tests/integration/flows/test_logging_flow.py` | `story_to_pdf`、`ocr`、`rank`、`dictation_zh` 的任务上下文前缀写入日志文件，PDF 失败记录异常 |
| `tests/integration/flows/test_model_chain.py` | 用 `tests/fixtures` 真实模型返回驱动 OCR 拆词、打分、写故事、默写与中文默写（含两类坏回复的重发追问与容错） |

### 5.5 `tests/integration/app/`：入口与配置装配

| 测试文件 | 覆盖内容 |
| --- | --- |
| `tests/integration/app/test_entry_smoke.py` | 真实入口冒烟：子进程按文档命令启动 `python -m src.main_cli` / `src.main_web`，验证 `__main__` 守卫、依赖预检、菜单退出与页面注册；第三方依赖用临时 stub，API Key 校验用本地假服务 |
| `tests/integration/app/test_workspace_config.py` | 工作目录配置校验链路：无配置按失败类型决定是否建模板、已有配置不改动、配置非法/网络失败/模板写失败的结果 |
| `tests/integration/app/test_workspace_setup.py` | 命令行工作目录设置：已有 images 不再询问；缺 images 时询问来源目录并复制；来源/工作目录非法或复制失败时重输且不切换工作目录 |
| `tests/integration/app/test_workspace_setup_private.py` | Web 工作目录设置：复制失败与成功时的 busy 状态、通知、是否切换目录与应用配置 |
| `tests/integration/app/test_web_logging_private.py` | `main_web` 的 `_WebLogHandler` 格式化界面文案与诊断日志、重复挂载不叠加、异常堆栈只进 Web 日志 |

### 5.6 `tests/integration/llm/`：模型客户端白盒

| 测试文件 | 覆盖内容 |
| --- | --- |
| `tests/integration/llm/test_client_logging_private.py` | `llm.client` 用量/推理摘要/截断/请求失败记录的结构字段，配置更新日志不泄露 API Key |

### 5.7 `tests/live/`

| 测试文件 | 覆盖内容 |
| --- | --- |
| `tests/live/test_live_api.py` | 用真实配置调用 `/models` 校验 API Key 可用（不消耗 token），缺 Key 或配置非法时失败并提示路径 |

## 6. 新增与修改测试

- 新功能必须带测试；修 bug 先补一条能复现失败的用例，再修代码。
- 纯函数/单模块行为放 `tests/unit/<src 包名>/`，跨模块链路放 `tests/integration/flows/`，仓库级契约放 `tests/integration/contracts/`，入口/配置装配放 `tests/integration/app/`；真实模型回归放 `tests/live/` 或 `tests/fixtures/` 样本。
- 新增测试文件后立刻更新第 5 节清单与对应的包 README「相关测试」表，并放到对应子目录；`test_verify_docs.py` 会校验文档里反引号引用的路径真实存在，`test_verify_test_hygiene.py` 会校验清单同步与公开测试不碰私有成员。
- 改动提示词、数据字段或日志文案时，不需要同步改测试里的整句断言（测试只断言行为）；如果确实改了行为契约，改对应行为断言并在提交信息里说明。
- 覆盖率口径与底线见 `.coveragerc` 与 [项目规范 C4](../docs/CONVENTIONS.md#c4-测试覆盖率与类型检查)；离线改动提交前执行 `pytest`、`pytest --cov` 与 `python -m mypy`。
