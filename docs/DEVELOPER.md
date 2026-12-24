# 开发者手册（Developer Guide）

> 面向要改代码、调提示词或做二次开发的人。使用说明见 [用户手册](USER.md)，项目总览见 [README](README.md)，硬约束与判定方式见[项目规范](CONVENTIONS.md)。

## 1. 架构总览

命令行走完一条"图片 → 词条 → 分数 → 故事 → PDF"的链路，代码按职责分为四层加一个入口：

```
src/                          包根：内部导入全部是相对导入（启动用 python -m src.main_cli）
main_cli.py / main_web.py     入口：命令行菜单 / NiceGUI 网页
  └── flows/                  业务流程（ocr → rank → story → dictation → writing_picker）与 JSON 容错
        ├── core/             数据契约、词条库、选词、渲染
        │     └── infra/      路径、文件 IO、PDF、命令行输入
        └── llm/              模型调用与提示词（零内部依赖，与 infra 同为最底层适配器）
```

**依赖方向严格自下而上单向**，只能依赖同级或更低层：

```
infra(0) / llm(0)  →  core(1)  →  flows(2)  →  main(3)
```

- `infra` 与 `llm` 并列最底层：两者都不依赖任何内部模块（`llm` 只发消息拿文本，不解析业务结构）。
- `flows` 之间的横向依赖必须显式列入白名单：`flows.story → flows.rank`（写故事前自动补打分），以及 `rank` / `ocr` / `dictation` / `writing_picker` → `flows.json_retry`（共用 JSON 容错）。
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

### 3.1 配置文件契约

`geh_settings.json` 允许的字段只有 `api_key`、`base_url`、`model`、`prompts`，不写 `version`。`prompts` 只允许 `ocrer`、`jsoner`、`ranker`、`translator`、`story_maker`、`writing_picker` 六个键；任意层级的未知字段、类型错误都会在读取时抛 `ConfigError`。空字符串语义：`api_key` 空串时读取 `DEEPSEEK_API_KEY`；`base_url`、`model` 空串使用内置值；`prompts` 某键为空串或纯空白时不覆盖该项，非空值按原文使用。模板由 `infra.config.build_template()` 统一生成，字段顺序固定为 `api_key`、`base_url`、`model`、`prompts`。

## 4. 关键设计决策

本节只做索引：每条决策的背景、选项与取舍、后果与验证都在 [docs/decision/](decision/README.md) 的对应记录里，这里不复述。

| 编号 | 决策 | 状态 |
| --- | --- | --- |
| [0001](decision/0001-pdfpecker-lazy-load.md) | pdfpecker 懒加载 | 已采纳 |
| [0002](decision/0002-single-event-loop-client-singleton.md) | 单事件循环与客户端单例 | 已采纳 |
| [0003](decision/0003-no-lock-on-ocr-write.md) | 识别落盘不加锁 | 已采纳 |
| [0004](decision/0004-blocking-calls-in-thread.md) | 同步阻塞调用进线程 | 已采纳 |
| [0005](decision/0005-path-sandbox.md) | 路径沙箱 | 已采纳 |
| [0006](decision/0006-idempotency-first.md) | 幂等优先 | 已采纳 |
| [0007](decision/0007-two-layer-retry.md) | 两层容错、职责正交 | 已采纳 |
| [0008](decision/0008-isolate-flow-failures.md) | 单流程失败不退出 | 已采纳 |
| [0009](decision/0009-unified-logging.md) | 统一日志不破坏界面输出 | 已采纳 |
| [0010](decision/0010-workspace-without-images.md) | 工作目录不强制 images | 已采纳 |

## 5. 并发与容错参数

| 常量                                  | 位置                                                      | 默认                        | 作用                                             |
| ----------------------------------- | ------------------------------------------------------- | ------------------------- | ---------------------------------------------- |
| `IMAGE_CONCURRENCY`                 | `flows/ocr.py`                                          | 50                        | 同时识别的图片数                                       |
| `BATCH_SIZE`                        | `flows/rank.py`                                         | 25                        | 一次打分请求的词条数                                     |
| `ROUNDS`                            | `flows/rank.py`                                         | 3                         | 随机分组打分轮数，决定请求量与稳定性                             |
| `MAX_CONCURRENCY`                   | `flows/rank.py`                                         | 50                        | 同时进行的打分请求数                                     |
| `MAX_ATTEMPTS`                      | `flows/rank.py` / `flows/ocr.py` / `flows/dictation.py` / `flows/writing_picker.py` | 3                         | 模型返回内容不合格时同一对话追问的最大尝试次数（含首次）                   |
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

测试分层、公开/私有测试约定、夹具、逐文件覆盖清单与常用命令见 [tests/README.md](../tests/README.md)；逐条门禁见 [tests/VERIFY.md](../tests/VERIFY.md)。离线测试不联网、不需要 Key；`tests/live` 默认不进入 `pytest` 收集，必须显式指定。

### 6.3 手动调试脚本（会真实调用模型）

`src/dev/` 下的脚本用真实 Key 调模型、只看输出不做断言，用来人工验证 OCR / 拆词等链路；运行方式、脚本清单与约定见 [src/dev/README.md](../src/dev/README.md)。它们不参与默认测试，需要显式运行的在线用例是 `pytest tests/live`。

## 7. 扩展指南

**新增一个菜单流程**

1. 在 `flows/` 对应文件（或新文件）实现入口，输入校验用 `infra/cli.py`，路径用 `infra/paths.py` 派生；
2. `main_cli.py` 的 `MENU` 与 `CHOICES` 同时加编号；
3. `run_choice` 增加分支，只做"取输入 + 调用入口"，异常交给 `interact` 统一兜底；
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

**调整故事人名名单**

改 `src/llm/prompts.py` 里的 `STORY_NAMES` 候选池即可，不用动提示词正文；每次写故事由 `draft_story` 随机抽 `STORY_NAME_SAMPLE`（默认 6）个，再由 `build_story_messages` 放进 user 消息开头，整份名单不会进提示词。内置 `story_maker` 的 system 文本固定、不含占位符，以保持前缀缓存（见 [决策 0011](decision/0011-stable-story-system-prompt.md)）。自定义 `story_maker` 提示词时若保留 `{names}` 占位符，名单会按旧行为替换进 system；没有占位符则仍放进 user 消息。

**新增工作目录子目录**

只在 `infra/paths.py` 增加派生函数，并在 `ask_workspace` 里按需 `makedirs`；不要在业务层拼路径。

## 8. 代码约定

完整规范（含判定方式与违规处理）见[项目规范（CONVENTIONS.md）](CONVENTIONS.md)，agent 常驻速查见 [AGENTS.md](../AGENTS.md)；这里不再复述摘要。

## 9. 已知边界

- **同名 json 已存在则跳过**：想重新识别某张图片需手动删除 `data/json` 下对应的 json；不同图片之间仍不做词条去重。
- **全局单工作目录**：`_WORKSPACE` 是进程级状态，一个进程同时只能处理一个工作目录；Web 端运行中会拒绝切换（`on_set_workspace` 检查 `_RUNNING`），`main_cli.py` 只在开头设置一次，换目录需重启。
- **运行时全量汇总**：打分与写故事每次都在内存里汇总 `data/json` 下全部词条文件，词条量大时汇总与选词是 O(全量) 的内存操作；打分只写回有变化的文件。
- **多轮打分成本**：`ROUNDS=3` 意味着约 3 倍请求量，词条多时耗时与费用明显。
- **模型链路以手动验证为主**：离线测试（`tests/` 的 `unit` / `integration`）只覆盖纯函数、基础设施与隔离后的解析/容错逻辑；`tests/live/` 目前只有 Key 校验冒烟，真实 OCR / 打分 / 写故事 / 翻译 / 写作表达整理回归仍需人工运行 `tests/live` 扩展用例或 `src/dev/` 下的脚本。
- **写作标签已落盘**：`writing_picker` 把每个词条的 `tag` 写回各自 json，重复运行只处理未打标签词条并重新生成 md/PDF；想对已打标签词条重新分类，用菜单选项 5（`core.store.clear_tags`）清除全部标签后再运行即可。

## 10. 许可

AGPL-3.0，详见仓库根目录 [LICENSE](../LICENSE)。Copyright (C) 2026 Mason 朱懿。
