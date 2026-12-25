# 开发者手册（Developer Guide）

> 面向要改代码、调提示词或做二次开发的人。使用说明见 [用户手册](USER.md)，项目总览见 [README](README.md)，硬约束与判定方式见[项目规范](CONVENTIONS.md)。

## 1. 架构总览

命令行走完一条"图片 → 词条 → 分数 → 故事 → PDF"的链路，代码按职责分为四层加一个入口，**依赖方向严格自下而上单向**，只能依赖同级或更低层：

```
infra(0) / llm(0)  →  core(1)  →  flows(2)  →  main_cli / main_web(3)
```

- `infra` 与 `llm` 并列最底层：两者都不依赖任何内部模块（`llm` 只发消息拿文本，不解析业务结构）。
- `flows` 之间的横向依赖必须显式列入白名单并写明理由，清单见 [项目规范 C1.3](CONVENTIONS.md#c1-单向依赖不得反向)。
- `core` 不碰文件系统，`select` / `render` / `schema` 是纯逻辑；所有路径都由调用方传入或从 `infra.paths` 取。

依赖方向、相对导入与 `__all__` 的硬约束和判定方式见[项目规范 C1/C2](CONVENTIONS.md)；入口的两段式依赖预检见 [src/README.md](../src/README.md)；统一日志的分流、轮转与任务上下文见 [infra/README.md](../src/infra/README.md)。

## 2. 模块职责

本节只留地图，**逐模块的公开接口、实现要点与边界都在各包 README 里**（同一份信息只放一处，避免两处维护）：

| 位置 | 职责 | 细节 |
| --- | --- | --- |
| `src/`（包根 + `main_cli.py` / `main_web.py` 两个入口） | 相对导入的根；菜单式命令行与 NiceGUI 网页入口，只做输入校验与流程分发 | [src/README.md](../src/README.md) |
| `src/infra/` | 第 0 层：工作目录状态、文件读写、PDF、命令行输入、配置、启动预检与统一日志 | [src/infra/README.md](../src/infra/README.md) |
| `src/llm/` | 第 0 层：模型客户端与提示词文本，零内部依赖 | [src/llm/README.md](../src/llm/README.md) |
| `src/core/` | 第 1 层：数据契约、词条库、选词、渲染 | [src/core/README.md](../src/core/README.md) |
| `src/flows/` | 第 2 层：OCR → 打分 → 故事 → 默写版 → 写作表达整理的编排与 JSON 容错 | [src/flows/README.md](../src/flows/README.md) |
| `src/dev/` | 手动调试脚本，真实调用模型，不进离线测试 | [src/dev/README.md](../src/dev/README.md) |

每个模块的职责一句话写在模块 docstring 里，包 README 的“模块一览”与它同源。这是[项目规范 C3](CONVENTIONS.md#c3-文档与代码对齐)的强制要求：`tests/integration/contracts/test_verify_docs.py` 会校验“每个包有 README”“每个模块都被所属 README 提到”“文档引用的名称真实存在”。

## 3. 数据契约

```python
class WordItem(TypedDict):
    en: str            # 英文单词 / 短语 / 搭配
    zh: str            # 中文释义
    score: float | None  # 未打分为 None；已打分为多轮平均分（一位小数）
    tag: str | None      # 写作分类标签：practical / continuation / both / unimportant / None（未打标签）
```

每张图片对应一个词条文件，固定为 `{"items": [WordItem, ...]}`：`images/<名>.<后缀>` 对应 `data/json/<名>.json`（同一目录里主名相同、后缀不同时按路径排序依次加 `_2`、`_3`），对应关系只由文件名决定，文件里不写来源字段。`data/json` 下全部 `*.json` 合起来就是词条库：打分与写故事时由 `core.store.load_library` 在运行时汇总成一份全局列表，磁盘上不再有汇总文件，分数、标签写回各自所属的图片文件。旧版的 `data/json/words.json` 不迁移、不删除，若存在就作为其中一个普通词条文件继续参与汇总。

修改字段时必须同步四处：`core/schema.py` 的键名常量 → `store` / `render` / `select` 的使用点 → `llm/prompts.py` 里各提示词的 JSON 结构说明 → `tests/unit/core/test_schema.py` 等纯函数断言。

故事产物除 `output/md` 下的 md 与 `output/pdf` 下的 PDF 外，还会把词汇清单附在故事末尾，并在 md 同目录同主名保存 `.vocab.json`（路径由 `infra.paths.vocab_json_path` 派生）：结构为 `{"items": [{"en": ..., "zh": ...}, ...]}`，按故事中加粗出现顺序逐条对应（同一英文出现多次就重复列出，各自带语境译文）。清单由 `flows.story` 在写故事后追问模型并严格校验（逐处对应、`en` 与加粗一致、`zh` 非空）；通过后用 `core.render.append_story_vocab_section` 在故事 md 末尾追加 `## 词汇清单（N 条）` 与四列表格（与写作表达整理共用 `core.render.markdown_table` 版式，逐处全列不去重、不使用加粗），`.vocab.json` 保持同样的逐处条目供程序读取。`flows.dictation` 生成默写版前先用 `core.render.strip_story_vocab_section` 移除故事末尾的词汇表，中文默写版仍优先复用 `.vocab.json` 的译文，缺失或对不上时回退逐段翻译。

### 3.1 配置文件契约

`geh_settings.json` 允许的字段只有 `api_key`、`base_url`、`model`、`prompts`，不写 `version`。`prompts` 只允许 `ocrer`、`jsoner`、`ranker`、`translator`、`story_maker`、`writing_picker` 六个键；任意层级的未知字段、类型错误都会在读取时抛 `ConfigError`。空字符串语义：`api_key` 空串时读取 `DEEPSEEK_API_KEY`；`base_url`、`model` 空串使用内置值；`prompts` 某键为空串或纯空白时不覆盖该项，非空值按原文使用。模板由 `infra.config.build_template()` 统一生成，字段顺序固定为 `api_key`、`base_url`、`model`、`prompts`。

## 4. 设计决策

每条设计决策的背景、选项与取舍、后果与验证都记录在[决策记录](decision/README.md)，索引也在那里维护，这里不再重复。

## 5. 并发与容错参数

| 常量                                  | 位置                                                      | 默认                        | 作用                                             |
| ----------------------------------- | ------------------------------------------------------- | ------------------------- | ---------------------------------------------- |
| `IMAGE_CONCURRENCY`                 | `flows/ocr.py`                                          | 50                        | 同时识别的图片数                                       |
| `BATCH_SIZE`                        | `flows/rank.py`                                         | 25                        | 一次打分请求的词条数                                     |
| `ROUNDS`                            | `flows/rank.py`                                         | 3                         | 随机分组打分轮数，决定请求量与稳定性                             |
| `MAX_CONCURRENCY`                   | `flows/rank.py`                                         | 50                        | 同时进行的打分请求数                                     |
| `MAX_ATTEMPTS`                      | `flows/rank.py` / `flows/ocr.py` / `flows/dictation.py` / `flows/writing_picker.py`（`flows/story.py` 复用 `dictation` 的） | 3                         | 模型返回内容不合格时同一对话追问的最大尝试次数（含首次）                   |
| `PICK_CONCURRENCY`                  | `flows/writing_picker.py`                              | 10                        | 同时进行的写作标签按页请求数；每页未打标签词条一组只请求一次            |
| `max_retries`                       | `llm/client.py`                                         | 2                         | 传输类故障由 SDK 重试的次数（总尝试 3 次），含退避并遵循 `Retry-After` |
| `STORY_CONCURRENCY`                 | `flows/story.py`                                        | 5                         | 同时生成的故事数上限；篇数超过它时 CLI / Web 入口先要求二次确认          |
| `UNDERLINE_RATIO` / `MIN_UNDERLINE` | `flows/dictation.py`                                    | 0.5 / 4                   | 横线长度比例与最短长度                                    |
| `max_tokens` / `model`              | `llm/client.py`                                         | 100000 / `deepseek-flash` | 模型输出上限与模型名（模型名可由配置覆盖）                     |

打分前先把 `data/json` 下全部图片词条文件汇总成一个全局列表，`random.shuffle` 在这个全局列表上做，所以分组会跨文件混合、不局限于单张图片；写故事选词同样在这个全局列表上进行。

遇到接口限流（429）时优先调小三个并发常量；提高 `ROUNDS` 会线性增加打分成本，但能压低单轮噪声。

## 6. 本地开发

### 6.1 环境

```powershell
pip install -r src/requirements.txt
pip install -r src/requirements-dev.txt   # 可选：跑测试、覆盖率与类型检查需要 pytest、pytest-cov、mypy
$env:DEEPSEEK_API_KEY = "sk-xxxx"
python -m src.main_cli      # 命令行入口
python -m src.main_web      # 网页入口，浏览器会自动打开 http://127.0.0.1:8080
```

macOS / Linux 下等价写法：把 `$env:DEEPSEEK_API_KEY = "sk-xxxx"` 换成 `export DEEPSEEK_API_KEY="sk-xxxx"`，命令用 `python3`（`pip` 不可用时用 `python3 -m pip`）。下文命令均以 Windows 为例。

所有命令都在**仓库根目录**执行，且必须用 `-m` 模块方式：`src` 是包根、内部全是相对导入，把入口当脚本直接跑（`python src/main_cli.py`）时 `__package__` 为空，入口会直接提示改用模块方式。同理调试脚本也走 `python -m src.dev.ai`。

### 6.2 自动化测试（默认不需要 API Key）

测试分层、公开/私有测试约定、夹具、逐文件覆盖清单与常用命令见 [tests/README.md](../tests/README.md)；逐条门禁见 [tests/VERIFY.md](../tests/VERIFY.md)。离线测试不联网、不需要 Key；`tests/live` 默认不进入 `pytest` 收集，必须显式指定。任意分支 push 与每个 PR 由 GitHub Actions 自动运行 `python -m pytest --cov` 与 `python -m mypy`，只安装 `src/requirements-dev.txt`、不跑 `tests/live`；`main` 分支保护要求检查“离线测试与类型检查”通过（对管理员同样生效、不要求 PR、不限制推送），取舍见 [决策 0014](decision/0014-continuous-integration.md) 与 [决策 0015](decision/0015-main-branch-protection.md)。

### 6.3 推送与分支保护

`main` 要求 GitHub Actions 的检查“离线测试与类型检查”通过（对管理员同样生效，不要求 PR、不限制推送，禁止强推与删除；规则与取舍见 [tests/VERIFY.md · CI 自动执行](../tests/VERIFY.md#ci-自动执行) 与 [决策 0015](decision/0015-main-branch-protection.md)）。必需检查按提交 SHA 校验，推送前该提交必须已有成功结果，所以刚在本地新建的提交不能直接 `git push origin main`；日常流程是先推功能分支跑 CI，再把同一个提交快进到 `main`：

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

**新增一个菜单流程**

1. 在 `flows/` 对应文件（或新文件）实现入口，输入校验用 `infra/cli.py`，路径用 `infra/paths.py` 派生；
2. 按 [C8](CONVENTIONS.md#c8-菜单选项同步) 同步 `main_cli.py` 的 `MENU`、`CHOICES` 与 `run_choice` 分支；
3. `run_choice` 的分支只做“取输入 + 调用入口”，异常交给 `interact` 统一兜底；
4. 若产生新文件，md 落在 `output/md/`、pdf 落在 `output/pdf/`，且遵守沙箱校验；
5. 跑 `pytest`。

**新增一次模型调用**

- 提示词写在 `llm/prompts.py`，JSON 契约与 `core/schema.py` 对齐；
- 纯文本输出用 `ask_ai_notool`（`llm/client.py`）；需要结构化结果用 `flows/json_retry.py` 的 `ask_json_with_retry`（提供 `parse` 回调，让条数与字段校验统一）；
- 批量并发用 `Semaphore` 控并发，用 `gather(..., return_exceptions=True)` 收集结果，别在业务里手写重试循环；传输故障交给 SDK（`max_retries=2`），内容不合格交给 `ask_json_with_retry`。

**调整打分口径**

只改 `ranker` 提示词即可，分数解析在 `_parse_score` 中固定夹到 1–10；若想扩大分数区间，需同步修改提示词、`_parse_score` 与用户文档。

**调整故事篇幅**

改 `story_maker`（注意：`_story_maker_source` 是历史保留版本，改了不生效）。

**调整故事词汇清单**

改 `llm/prompts.py` 的 `STORY_VOCAB_PROMPT`（固定内置，不参与配置覆盖）与 `flows/story.py` 的 `_parse_vocab` 校验；校验由 `_collect_vocab_problems` 一次汇总条数、逐项英文、空译文、多余与缺少项等全部问题再抛出，纠正消息会完整带给模型。清单格式属于程序严格校验的契约，改动时同步提示词、校验回调与测试。

**调整故事人名名单**

改 `src/llm/prompts.py` 里的 `STORY_NAMES` 候选池即可；名单如何随机抽样、注入 user 消息与自定义占位符兼容见 [llm/README.md](../src/llm/README.md)，取舍见 [决策 0011](decision/0011-stable-story-system-prompt.md)。

**新增工作目录子目录**

只在 `infra/paths.py` 增加派生函数，并在 `ask_workspace` 里按需 `makedirs`；不要在业务层拼路径。

## 8. 代码约定

完整规范（含判定方式与提交前自检）见[项目规范（CONVENTIONS.md）](CONVENTIONS.md)，agent 常驻速查见 [AGENTS.md](../AGENTS.md)；这里不再复述摘要。

## 9. 已知边界

- **同名 json 已存在则跳过**：想重新识别某张图片需手动删除 `data/json` 下对应的 json；不同图片之间仍不做词条去重。
- **全局单工作目录**：`_WORKSPACE` 是进程级状态，一个进程同时只能处理一个工作目录；Web 端运行中会拒绝切换（`on_set_workspace` 检查 `_RUNNING`），`main_cli.py` 只在开头设置一次，换目录需重启。
- **运行时全量汇总**：打分与写故事每次都在内存里汇总 `data/json` 下全部词条文件，词条量大时汇总与选词是 O(全量) 的内存操作；打分只写回有变化的文件。
- **多轮打分成本**：`ROUNDS=3` 意味着约 3 倍请求量，词条多时耗时与费用明显。
- **模型链路以手动验证为主**：离线测试（`tests/` 的 `unit` / `integration`）只覆盖纯函数、基础设施与隔离后的解析/容错逻辑；`tests/live/` 目前只有 Key 校验冒烟，真实 OCR / 打分 / 写故事 / 翻译 / 写作表达整理回归仍需人工运行 `tests/live` 扩展用例或 `src/dev/` 下的脚本。

许可：AGPL-3.0，详见[用户手册 · 许可](USER.md#9-许可)与根目录 [LICENSE](../LICENSE)。Copyright (C) 2026 Mason 朱懿。
