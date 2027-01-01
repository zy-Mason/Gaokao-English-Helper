# 开发者手册（Developer Guide）

> 面向要改代码、调提示词或做二次开发的人。使用说明见 [用户手册](USER.md)，项目总览见 [README](README.md)，硬约束与判定方式见[项目规范](CONVENTIONS.md)。

## 1. 架构总览

命令行走完一条"素材（图片或 txt/md）→ 词条 → 分数 → 故事 → PDF"的链路，代码按职责分为四层加两个入口，**依赖方向严格自下而上单向**，只能依赖同级或更低层：

```
infra(0) / llm(0)  →  core(1)  →  flows(2)  →  main_cli(3) / main_headless(3)
```

- `infra` 与 `llm` 并列最底层：两者都不依赖任何内部模块（`llm` 只发消息拿文本，不解析业务结构）。
- 素材统一放在工作目录的 `data/source/`，图片与 txt/md 混放；`flows.source_import` 按后缀分派：图片走 `flows.ocr` 的视觉识别链，txt/md 走 `flows.text_import` 的本地读取与分块整理链，两者共用词条 json 命名与落盘规则。
- `flows` 之间的横向依赖必须显式列入白名单并写明理由，规则见 [项目规范 C1.3](CONVENTIONS.md#c1-依赖规范)。
- `core` 不碰文件系统，`select` / `render` / `schema` 是纯逻辑；所有路径都由调用方传入或从 `infra.paths` 取。

依赖方向、相对导入与 `__all__` 的硬约束和判定方式见[项目规范 C1](CONVENTIONS.md)；入口的两段式依赖预检见 [src/README.md](../src/README.md)；统一日志的分流、轮转与任务上下文见 [log.py](../src/infra/log.py) 的模块 docstring。

## 2. 模块职责

本节只留地图：包 README 提供包定位、模块清单与边界，公开接口与实现细节以模块 docstring 与 `__all__` 为准（同一份信息只放一处，避免两处维护）：

| 位置 | 职责 | 细节 |
| --- | --- | --- |
| `src/`（包根 + `main_cli.py` / `main_headless.py` 入口） | 相对导入的根；菜单式命令行入口与 headless 入口，只做输入校验、流程分发与结果摘要 | [src/README.md](../src/README.md) |
| `src/infra/` | 第 0 层：工作目录状态与素材目录、旧版目录兼容搬迁、文件读写、PDF、命令行输入、配置、启动预检与统一日志 | [src/infra/README.md](../src/infra/README.md) |
| `src/llm/` | 第 0 层：模型客户端与提示词文本，零内部依赖 | [src/llm/README.md](../src/llm/README.md) |
| `src/core/` | 第 1 层：数据契约、词条库、选词、渲染 | [src/core/README.md](../src/core/README.md) |
| `src/flows/` | 第 2 层：统一素材导入（图片 OCR + txt/md 文本整理）→ 打分 → 故事 → 默写版 → 写作表达整理的编排与 JSON 容错 | [src/flows/README.md](../src/flows/README.md) |
| `src/dev/` | 手动调试脚本，真实调用模型，不进离线测试 | [src/dev/README.md](../src/dev/README.md) |

每个模块的职责一句话写在模块 docstring 里；包 README 只保留包定位、模块清单与边界，不再维护逐模块实现摘要。文档对齐与引用校验的硬约束见[项目规范 C3](CONVENTIONS.md#c3-文档规范)。

## 3. 数据契约

```python
class WordItem(TypedDict):
    en: str            # 英文单词 / 短语 / 搭配
    zh: str            # 中文释义
    score: float | None  # 未打分为 None；已打分为多轮平均分（一位小数）
    tag: str | None      # 写作分类标签：practical / continuation / both / unimportant / None（未打标签）
```

每份素材文件对应一个词条文件，固定为 `{"items": [WordItem, ...]}`：素材统一放在工作目录的 `data/source/`（图片与 txt/md 混放），`data/source/<名>.<后缀>` 对应 `data/json/<名>.json`（同主名、不同后缀时按路径排序依次加 `_2`、`_3`），对应关系只由文件名决定，文件里不写来源字段。`data/json` 下全部 `*.json` 合起来就是词条库：打分与写故事时由 `core.store.load_library` 在运行时汇总成一份全局列表，磁盘上不再有汇总文件，分数、标签写回各自所属的素材词条文件。旧版的 `data/json/words.json` 不迁移、不删除，若存在就作为其中一个普通词条文件继续参与汇总。

txt/md 按**非结构化文本**处理：不做词表格式解析，统一按空行与 Markdown 标题分块后交给现有 `jsoner` 提示词整理。每个文本文件独立成功或整体失败（任一块重试后仍失败则不写 json），文件内按 `(en, zh)` 去重保序，跨文件不去重；编码与分块细节以 `flows/text_import.py` 的模块与函数 docstring 为准。旧版 `<工作目录>/images` 在首次 `prepare_workspace` 时自动搬迁合并进 `data/source`（同内容去重、同名不同内容给旧文件加 `_legacy` 后缀），兼容代码的标记与 2.0 移除步骤见 [COMPAT-2.0.md](COMPAT-2.0.md)。`data/source` 与旧版 `images` 的扫描都只覆盖下一层文件：迁移会保留旧子目录结构，子目录里的素材不会被自动导入，需要时须手动移到 `data/source` 顶层。

修改字段时必须同步四处：`core/schema.py` 的键名常量 → `store` / `render` / `select` 的使用点 → `llm/prompts.py` 里各提示词的 JSON 结构说明 → `tests/unit/core/test_schema.py` 等纯函数断言。

故事产物除 `output/md` 下的 md 与 `output/pdf` 下的 PDF 外，还会在 `data/stories` 下保存与故事 md 同主名的数据 json（路径由 `infra.paths.story_json_path` 派生）：结构为 `{"story": "纯故事原文", "items": [{"en": ..., "zh": ...}, ...]}`，清单按故事中加粗出现顺序逐条对应（同一英文出现多次就重复列出，各自带语境译文），与词条库 `data/json` 分开以免被 `core.store.load_library` 当成词条汇总。清单由 `flows.story` 在写故事后追问模型并严格校验（逐处对应、`en` 与加粗一致、`zh` 非空）；通过后把 `story` 原文与 `items` 写入数据 json，并用 `core.render.append_story_vocab_section` 在故事 md 末尾追加 `## 词汇清单（N 条）` 与四列表格（与写作表达整理共用 `core.render.markdown_table` 版式，逐处全列不去重、不使用加粗）。`flows.dictation` 的 `dictation` 与 `dictation_zh` 都直接从数据 json 读取 `story` 原文，不再从混有词汇表的 md 中剥离；`dictation_all` 与 `dictation_zh_all` 对 `output/md` 下全部故事（排除默写版、写作整理与合并产物）逐篇调用并转 PDF，单篇失败只跳过不影响同批其他故事；中文默写版优先复用同一 json 的 `items` 译文，清单对不上时回退逐段翻译，数据 json 缺失时报错提示重新生成故事。

### 3.1 配置文件契约

`geh_settings.json` 允许的字段只有 `api_key`、`base_url`、`model`、`prompts`、`story_names`，不写 `version`。`prompts` 只允许 `ocrer`、`jsoner`、`ranker`、`translator`、`story_maker`、`writing_picker` 六个键，每个键填写提示词文件的绝对路径（仅 `.md` / `.txt`，不受工作目录限制），由 `infra.config.resolve_settings()` 读入正文后交给 `llm.prompts.configure_prompts`，`Settings.prompts` 仍是「键 → 提示词正文」；`story_names` 是非空字符串数组，完全替换故事人名候选池；任意层级的未知字段、类型错误都会在读取时抛 `ConfigError`。空字符串语义：`api_key` 空串时读取 `DEEPSEEK_API_KEY`；`base_url`、`model` 空串使用内置值；`prompts` 某键为空串或纯空白时不覆盖该项，非空值必须是绝对路径且文件存在、后缀合法、内容非空，否则抛 `ConfigError` 并指出键名与路径；`story_names` 为空数组时回退内置候选池。模板由 `infra.config.build_template()` 统一生成，字段顺序固定为 `api_key`、`base_url`、`model`、`prompts`、`story_names`。

### 3.2 Headless 任务 JSON 契约

`main_headless` 与交互入口的选项 13 共用任务 JSON：顶层只允许 `workspace`（必填，工作目录绝对路径）、`source_dir`（可选，统一素材来源目录绝对路径）、`image_source`（可选，旧版兼容字段，仅复制图片，与 `source_dir` 互斥）与 `tasks`（必填，非空数组）。每个任务只写 `action` 与对应参数：`ocr`、`rank`、`writing`、`story`、`dictation_en`、`dictation_zh`、`pdf`、`merge`、`clear_scores`、`clear_tags`；`ocr` 处理 `data/source` 下的全部素材（图片 OCR + txt/md 文本整理），`full` 动作已移除（等价写法是按顺序执行 `ocr`、`rank`、`writing`、`story`、`merge`，交互菜单 7 仍保留完整流程）；只有 `story` 另带必填正整数 `pool_num`、`word_num`，可选 `count`（1 到 `STORY_CONCURRENCY`）与 `pdf`（布尔），其余动作不接受额外字段。解析与结构校验是 `flows.headless.build_plan` 的纯函数，路径与文件系统前提由 `flows.headless.validate_task_file` 校验：任务 JSON 不要求位于 `workspace` 内（只要求绝对路径、文件存在），`source_dir` 与旧版 `image_source` 同样可以位于工作目录之外。显式给出 `source_dir` 或 `image_source` 时始终校验其存在且含对应素材，并在执行前复制进 `data/source`（`source_dir` 复制图片与 txt/md，`image_source` 只复制图片；目标已有同名文件覆盖）；未显式给出时要求工作目录的 `data/source` 或旧版 `images` 下至少有一个受支持素材，否则含 `ocr` 任务时报错。执行由 `flows.headless.execute_plan` 顺序跑完全部任务，失败即停并返回执行摘要；`main_headless` 把摘要以单行 JSON 写到 stdout（日志与界面文案改走 stderr），退出码 0 成功、1 依赖 / 工作目录 / 配置失败、2 任务 JSON 无效、3 任务执行失败。取舍见[决策 0019](decision/0019-headless-entry.md)与[决策 0021](decision/0021-unified-source-dir.md)。

## 4. 设计决策

每条设计决策的背景、选项与取舍、后果与验证都记录在[决策记录](decision/README.md)，索引也在那里维护，这里不再重复。

## 5. 并发与容错参数

| 常量                                  | 位置                                                      | 默认                        | 作用                                             |
| ----------------------------------- | ------------------------------------------------------- | ------------------------- | ---------------------------------------------- |
| `IMAGE_CONCURRENCY`                 | `flows/ocr.py`                                          | 50                        | 同时识别的图片数                                       |
| `TEXT_CONCURRENCY`                  | `flows/text_import.py`                                  | 10                        | 同时整理的文本文件数，与图片并发分开计数 |
| `TEXT_CHUNK_CHARS`                  | `flows/text_import.py`                                  | 3000                      | 单块文本目标字符数，决定长文本的模型请求次数 |
| `BATCH_SIZE`                        | `flows/rank.py`                                         | 25                        | 一次打分请求的词条数                                     |
| `ROUNDS`                            | `flows/rank.py`                                         | 3                         | 随机分组打分轮数，决定请求量与稳定性                             |
| `MAX_CONCURRENCY`                   | `flows/rank.py`                                         | 50                        | 同时进行的打分请求数                                     |
| `MAX_ATTEMPTS`                      | `flows/rank.py` / `flows/ocr.py` / `flows/dictation.py` / `flows/writing_picker.py`（`flows/story.py` 复用 `dictation` 的） | 3                         | 模型返回内容不合格时同一对话追问的最大尝试次数（含首次）                   |
| `PICK_CONCURRENCY`                  | `flows/writing_picker.py`                              | 10                        | 同时进行的写作标签按页请求数；每页未打标签词条一组只请求一次            |
| `max_retries`                       | `llm/client.py`                                         | 2                         | 传输类故障由 SDK 重试的次数（总尝试 3 次），含退避并遵循 `Retry-After` |
| `STORY_CONCURRENCY`                 | `flows/story.py`                                        | 5                         | 同时生成的故事数上限；篇数超过它时 CLI 入口先要求二次确认          |
| `UNDERLINE_RATIO` / `MIN_UNDERLINE` | `flows/dictation.py`                                    | 0.5 / 4                   | 横线长度比例与最短长度                                    |
| `max_tokens` / `model`              | `llm/client.py`                                         | 100000 / `deepseek-flash` | 模型输出上限与模型名（模型名可由配置覆盖）                     |

打分前先把 `data/json` 下全部词条文件汇总成一个全局列表，`random.shuffle` 在这个全局列表上做，所以分组会跨文件混合、不局限于单份素材；写故事选词同样在这个全局列表上进行。

遇到接口限流（429）时优先调小三个并发常量；提高 `ROUNDS` 会线性增加打分成本，但能压低单轮噪声。

## 6. 本地开发

### 6.1 环境

安装、启动与 API Key 见[用户手册 · 安装与启动](USER.md#3-安装与启动)；开发额外安装 `pip install -r src/requirements-dev.txt`（pytest、pytest-cov、mypy）。

所有命令都在**仓库根目录**执行，且必须用 `-m` 模块方式：`src` 是包根、内部全是相对导入，把入口当脚本直接跑（`python src/main_cli.py`）时 `__package__` 为空，入口会直接提示改用模块方式。无人值守执行用 `python -m src.main_headless <任务 JSON 绝对路径>`；同理调试脚本也走 `python -m src.dev.ai`。

### 6.2 自动化测试（默认不需要 API Key）

测试分层、公开/私有测试约定、夹具与常用命令见 [tests/README.md](../tests/README.md)；逐条门禁、CI 与分支保护见 [tests/VERIFY.md](../tests/VERIFY.md)。离线测试不联网、不需要 Key；`tests/live` 默认不进入 `pytest` 收集，必须显式指定。

### 6.3 推送与分支保护

`main` 设有必需状态检查“离线测试与类型检查”（配置与取舍见 [tests/VERIFY.md · CI 自动执行](../tests/VERIFY.md#ci-自动执行) 与 [决策 0015](decision/0015-main-branch-protection.md)）。必需检查按提交 SHA 校验，推送前该提交必须已有成功结果，所以刚在本地新建的提交不能直接 `git push origin main`；日常流程是先推功能分支跑 CI，再把同一个提交快进到 `main`：

```bash
git switch -c fix-xxx
git add .
git commit -m "..."
git push -u origin fix-xxx     # 触发 CI，等“离线测试与类型检查”通过

git switch main
git merge --ff-only fix-xxx
git push origin main           # 推送的必须是 CI 已通过的同一提交

git push origin --delete fix-xxx
git branch -d fix-xxx
```

- 等待期间 `main` 被推进时 `--ff-only` 会失败：把功能分支 rebase 到最新 `main`，重新推送并等 CI，再快进 `main`。
- 也可以推功能分支后开 PR，CI 通过即可合并（不要求审核）。
- 推送凭据只通过环境变量或临时 `GIT_ASKPASS` 传入，不写入仓库配置或脚本。

### 6.4 手动调试脚本（会真实调用模型）

`src/dev/` 下的脚本用真实 Key 调模型、只看输出不做断言，用来人工验证 OCR / 拆词等链路；运行方式、脚本清单与约定见 [src/dev/README.md](../src/dev/README.md)。它们不参与默认测试，需要显式运行的在线用例是 `pytest tests/live`。

## 7. 扩展指南

**新增一种素材格式**

在 `infra/io.py` 的后缀集合与查找函数中登记格式，在 `flows/source_import.py` 按后缀分派到对应处理链，并同步 `data/source` 说明、文本/图片处理边界与测试；若需要新的模型提示词，按下面的“新增一次模型调用”处理。

**新增一个菜单流程**

1. 在 `flows/` 对应文件（或新文件）实现入口，输入校验用 `infra/cli.py`，路径用 `infra/paths.py` 派生；
2. 同步 `main_cli.py` 的 `MENU`、`CHOICES` 与 `run_choice` 分支；需要暴露给 headless 时同步 `flows/headless.py` 的 `TASK_ACTIONS`、`TASK_LABELS` 与 `_run_task`；
3. `run_choice` 的分支只做“取输入 + 调用入口”，异常交给 `interact` 统一兜底；
4. 若产生新文件，md 落在 `output/md/`、pdf 落在 `output/pdf/`，路径由 `infra.paths` 派生并落在工作目录内；
5. 跑 `pytest`。

**新增一次模型调用**

- 提示词写在 `llm/prompts.py`，JSON 契约与 `core/schema.py` 对齐；
- 纯文本输出用 `ask_ai_notool`（`llm/client.py`）；需要结构化结果用 `flows/json_retry.py` 的 `ask_json_with_retry`（提供 `parse` 回调，让条数与字段校验统一）；
- 批量并发用 `Semaphore` 控并发，用 `gather(..., return_exceptions=True)` 收集结果，别在业务里手写重试循环；传输故障交给 SDK（`max_retries=2`），内容不合格交给 `ask_json_with_retry`。
- 新增可配置提示词：在 `llm/prompts.py` 加文本常量并登记 `PROMPT_DEFAULTS`，在 `infra/config.py` 的 `PROMPT_KEYS` 加同名键（两处不一致启动即抛 `ValueError`），并同步 `docs/USER.md` 的键说明；配置契约见 §3.1。

**调整打分口径**

只改 `ranker` 提示词即可，分数解析在 `_parse_score` 中固定夹到 1–10；若想扩大分数区间，需同步修改提示词、`_parse_score` 与用户文档。

**调整故事篇幅**

改 `story_maker`（注意：`_story_maker_source` 是历史保留版本，改了不生效）。

**调整故事词汇清单**

改 `llm/prompts.py` 的 `STORY_VOCAB_PROMPT`（固定内置，不参与配置覆盖）与 `flows/story.py` 的 `_parse_vocab` 校验；校验由 `_collect_vocab_problems` 一次汇总条数、逐项英文、空译文、多余与缺少项等全部问题再抛出，纠正消息会完整带给模型。清单格式属于程序严格校验的契约，改动时同步提示词、校验回调与测试。

**调整故事人名名单**

用户可在 `geh_settings.json` 的 `story_names` 完全替换候选池（入口调用 `configure_story_names` 应用，空数组回退内置 `STORY_NAMES`）；抽样、注入 user 消息与占位符兼容见 [prompts.py](../src/llm/prompts.py) 的 `build_story_messages`，取舍见 [决策 0011](decision/0011-stable-story-system-prompt.md) 与 [决策 0017](decision/0017-story-names-override.md)。

**新增工作目录子目录**

只在 `infra/paths.py` 增加派生函数，并在 `ask_workspace` 里按需 `makedirs`；不要在业务层拼路径。

## 8. 代码约定

完整规范（含判定方式与提交前自检）见[项目规范（CONVENTIONS.md）](CONVENTIONS.md)，agent 常驻速查见 [AGENTS.md](../AGENTS.md)；这里不再复述摘要。

## 9. 已知边界

- **同名 json 已存在则跳过**：想重新识别某份素材需手动删除 `data/json` 下对应的 json；不同素材之间仍不做词条去重（单个文本文件内部会按 `(en, zh)` 去重）。同主名多份素材按排序依次对应基础名、`_2`、`_3`；中途新增排序更靠前的同主名素材会使对应关系移位（新素材可能被当作已处理，旧素材可能被重新整理），需先删掉该主名已有 json 再重建。
- **文本按非结构化内容处理**：txt/md 不解析表格与词表结构，长文本会按块多次调用模型；单文件任一块最终失败则该文件整体不落盘，下次运行可重新尝试。
- **只扫描素材目录下一层**：`data/source`（以及迁移前的旧版 `images`）都不递归扫描子目录，旧 `images` 子目录迁移进 `data/source` 后同样不会被自动导入，需手动移到 `data/source` 顶层。
- **覆盖素材不自动重建词条**：重新复制同名素材会覆盖 `data/source` 里的原文件，但 `data/json` 下已存在的同名 json 仍按幂等规则跳过；修改素材内容后需先删掉对应 json 再重新建立词条库。
- **全局单工作目录**：`_WORKSPACE` 是进程级状态，一个进程同时只能处理一个工作目录；交互入口在开头设置一次（选项 13 确认执行时会切到任务 JSON 的 `workspace`），headless 入口使用任务 JSON 的 `workspace`；多目录并发需多进程。
- **运行时全量汇总**：打分与写故事每次都在内存里汇总 `data/json` 下全部词条文件，词条量大时汇总与选词是 O(全量) 的内存操作；打分只写回有变化的文件。
- **多轮打分成本**：`ROUNDS=3` 意味着约 3 倍请求量，词条多时耗时与费用明显。
- **模型链路以手动验证为主**：离线测试（`tests/` 的 `unit` / `integration`）只覆盖纯函数、基础设施与隔离后的解析/容错逻辑；`tests/live/` 目前只有 Key 校验冒烟，真实 OCR / 打分 / 写故事 / 翻译 / 写作表达整理回归仍需人工运行 `tests/live` 扩展用例或 `src/dev/` 下的脚本。

许可：AGPL-3.0，详见[用户手册 · 许可](USER.md#10-许可)与根目录 [LICENSE](../LICENSE)。Copyright (C) 2026 Mason 朱懿。
