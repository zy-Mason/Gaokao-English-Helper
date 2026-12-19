# 开发者手册（Developer Guide）

> 面向要改代码、调提示词或做二次开发的人。使用说明见 [用户手册](USER.md)，项目总览见 [README](README.md)。

## 1. 架构总览

命令行走完一条"图片 → 词条 → 分数 → 故事 → PDF"的链路，代码按职责分为四层加一个入口：

```
src/                          包根：内部导入全部是相对导入（启动用 python -m src.main_cli）
main_cli.py / main_web.py     入口：命令行菜单 / NiceGUI 网页
  └── flows/                  业务流程（ocr → rank → story → dictation）与 JSON 容错
        ├── core/             数据契约、词条库、选词、渲染
        │     └── infra/      路径、文件 IO、PDF、命令行输入
        └── llm/              模型调用与提示词（零内部依赖，与 infra 同为最底层适配器）
```

**依赖方向严格自下而上单向**，只能依赖同级或更低层：

```
infra(0) / llm(0)  →  core(1)  →  flows(2)  →  main(3)
```

- `infra` 与 `llm` 并列最底层：两者都不依赖任何内部模块（`llm` 只发消息拿文本，不解析业务结构）。
- `flows` 之间的横向依赖必须显式列入白名单：`flows.story → flows.rank`（写故事前自动补打分），以及 `rank` / `ocr` / `dictation` → `flows.json_retry`（共用 JSON 容错）。
- 该规则由 `tests/integration/test_layers.py` 用 AST 扫描全部 import 检查，违规直接判定失败。
- `core` 不碰文件系统，`select` / `render` / `schema` 是纯逻辑；所有路径都由调用方传入或从 `infra.paths` 取。
- **导入一律用相对导入**：`src` 是唯一的包根（`src/__init__.py`），同层用 `.schema`、跨包用 `..core.schema`（入口在包根，用 `.core.store`）；不写 `sys.path` 补丁，也不用 `core.x` 这类顶层绝对名，避免依赖启动目录或与第三方包重名。
- **公开接口用 `__all__` 声明**：每个模块（含入口与 `dev` 脚本）都必须定义 `__all__`，列全自身公开的函数、类与常量；以下划线开头的名称只在文件内部使用，其他模块不得导入，跨模块 import 只能使用目标 `__all__` 里的公开名称。该规则由 `tests/integration/test_public_api.py` 用 AST 校验。
- **入口两段式检查**：`main_cli.py` / `main_web.py` 只在作为 `__main__` 运行时、且在任何会导入第三方依赖的业务 import 之前调用 `infra.preflight.run_dependency_check("cli" | "web")`，只检查第三方依赖（依赖缺失时也能给出可读提示）；被测试导入时不触发。Key 与配置依赖工作目录，在选定工作目录后由 `infra.config.check_workspace_config` 完成，通过后入口调用 `llm.client.configure` 与 `llm.prompts.configure_prompts` 应用生效配置。

## 2. 模块职责

### 2.1 `main_cli.py`

| 函数                  | 职责                                               |
| ------------------- | ------------------------------------------------ |
| `MENU` / `CHOICES`  | 菜单文案与合法编号（含选项 10 生成配置模板），**两处必须同步**；新增选项两处都要改                   |
| `read_choice`       | NFKC 归一化输入（全角 `９` → `9`）                         |
| `ask_md_path`       | 询问 md 路径，回车则用 `find_latest_md()` 的默认值，并做工作目录沙箱校验 |
| `create_config_template` | 选项 10：调用 `infra.config.create_template(workspace_dir())`，报告模板路径；上层已有配置时打印“新模板优先生效”提示；已存在时打印拒绝原因 |
| `run_full_pipeline` | 完整流程：识别无产出则提前结束 → 打分 → 询问取词数与故事数 → 生成并转 PDF      |
| `run_choice`        | 单个选项的分发；每个分支只做"取输入 + 调用一个 flow 入口"               |
| `ask_workspace`     | 校验并设置工作目录、创建 `data/`、`output/`；`images/` 必须已存在      |
| `interact`          | 先确认工作目录 → `check_workspace_config` 校验配置与 Key → 失败打印原因与 `guide_text` 并 `SystemExit(1)`；通过后 `_apply_settings` 应用到 llm 客户端与提示词，之后每个流程执行完都回到菜单，单流程异常只打印并继续 |

`__main__` 中只有一个 `asyncio.run(interact())`：整个进程共用一个事件循环，`AsyncOpenAI` 客户端的连接池才能跨流程复用。

### 2.2 `main_web.py`

NiceGUI 页面入口，和 `main_cli.py` 共用同一套 flows，不重复实现业务：

| 位置                              | 职责                                                                                                                 |
| ------------------------------- | ------------------------------------------------------------------------------------------------------------------ |
| `_Tee`                          | 接管 `sys.stdout`，把 flows 里的 `print` 同时写进网页日志和后台输出；`__getattr__` 透传 `isatty` 等属性，uvicorn 配置日志时会用到                    |
| `WebUI._build`                  | 页面骨架：工作目录 → 词条库 → 写故事 → 默写版与 PDF → 运行日志                                                                            |
| `WebUI.start_flow` / `_execute` | `asyncio.create_task` 跑流程：点击立即返回、页面不卡；进程内 `_RUNNING` 保证同时只跑一个流程，异常只记日志不中断服务                                        |
| `WebUI._notify`                 | 包一层 `ui.notify`，页面已关闭（无 slot 上下文）时抛的 `RuntimeError` 直接吞掉，避免未捕获异常刷服务端日志                                             |
| `WebUI.refresh_status`          | 刷新工作目录、词条统计与最新故事；它跑在页面构建路径上，所以 `load_items` 抛的 `ValueError` 只降级成一行提示，不抛出去（否则整页 500 打不开）                            |
| `WebUI._flush_log`              | `ui.timer(0.5)` 按序号把新日志推给页面，多个标签页各自维护进度；同时把进程级 `_RUNNING` 同步到本页状态，别的标签页发起流程时本页也能看到“正在运行”                           |
| `WebUI.on_set_workspace` / `_validate_candidate` | 校验异步执行（`asyncio.to_thread`）：先 `validate_workspace` 校验目录，再 `check_workspace_config` 查找配置并联网校验 Key；全部通过后才 `prepare_workspace` 设置全局工作目录并应用配置。校验期间禁用设置与模板按钮；`_RUNNING` 非空拒绝切换，等待网络返回后会再次检查 `_RUNNING` 防止校验期间有流程启动 |
| `WebUI._show_config_error`      | 校验失败弹出 `ui.dialog`：显示错误原因与 `guide_text`，按钮为“取消”和异步“重新校验”；重新校验使用同一候选目录重新读取磁盘配置并联网校验，失败则刷新弹窗内容，通过后按成功分支应用工作目录 |
| `WebUI.on_create_template`      | 当前工作目录按钮：写入 `geh_settings.json` 模板；已存在时通知拒绝原因；上层已有配置时仍生成并提示新模板优先生效 |
| `WebUI._confirm_story_count`    | 篇数不超过 `STORY_CONCURRENCY` 直接执行；超过时弹 `ui.dialog` 确认，点“确定”才真正 `start_flow`                                           |
| 按钮回调                            | 只做“读输入 + `_positive_int` / `_resolve_md` 校验 + 调用 flow 入口”，与 `run_choice` 的分工一致；`_resolve_md` 依次校验沙箱、`.md` 扩展名与文件存在 |

`ui.run` 固定 `reload=False`：入口里持有全局日志、工作目录与 `AsyncOpenAI` 单例，热重载会把它们放进子进程而失效。工作目录仍是进程级状态，Web 服务同时只服务一个工作目录。  
运行中（`_RUNNING` 非空）`on_set_workspace` 直接拒绝切换；空闲时切换只刷新当前页，其它已打开标签页的路径显示要等它下一次刷新（流程结束或重开页面）才更新。校验失败不会切换工作目录，弹窗中修改配置文件后点“重新校验”即可原地重试。  
关掉浏览器标签页不会中断正在跑的流程：`_execute` 的收尾先复位 `_RUNNING` 与日志，UI 更新失败被吞掉，下一个流程照样能启动。

### 2.3 `infra/`（基础设施）

| 模块         | 关键点                                                                                                                                                                                                                                                   |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `paths.py` | 模块级 `_WORKSPACE` 保存当前工作目录，**全进程唯一**；`validate_workspace` 只校验目录存在且含 `images/` 并返回绝对路径（不改全局状态，Web 校验配置时先调用），`set_workspace` 在它之上写 `_WORKSPACE`，`prepare_workspace` 再创建 `data/`、`output/`；`words_json_path()` 等派生路径必须在 `set_workspace` 之后调用，不能存成常量；`is_in_workspace` 用 `normcase` 前缀比较（Windows 大小写不敏感）；`ensure_in_workspace` 越界抛 `ValueError` |
| `io.py`    | `get_file_object` 自动建目录与空文件（默认追加模式）；`find_images` 只看一层、按后缀白名单过滤；`find_latest_md` 递归扫描、默认排除文件名含 `_dictation` 的产物、按 `(mtime, path)` 取最大以保证结果稳定；`unique_path` 冲突时追加 `_2`、`_3`                                                                            |
| `pdf.py`   | `md_to_pdf` 先做沙箱校验，再 `import pdfpecker`（**函数内懒加载**），用字体栈 `cjk_style_sheet` 让正文与 code/pre 都能命中中文字体；输出与源 md 同目录同名                                                                                                                                       |
| `cli.py`   | `normalize_digits`（NFKC + strip）、`ask_positive_int` 循环校验、`ask_yes_no`（只认 y / yes / 是，回车算否）、`ask_word_num` / `ask_story_count(limit)` 语义化封装；篇数超过 `limit` 时用 `ask_yes_no` 二次确认，拒绝则重新输入（`limit` 由 `main_cli.py` 传 `STORY_CONCURRENCY`，infra 不反向依赖 flows） |
| `preflight.py` | 启动期依赖检查，仅用标准库（不 import 内部模块）：`check_dependencies(modules)` 实际逐个 `import` 检查依赖是否可导入（能发现缺失的传递依赖）；`run_dependency_check(entry)` 按入口依赖集（CLI：openai、pdfpecker；Web 另加 nicegui）检查，失败打印原因并 `SystemExit(1)`，不做任何网络请求 |
| `config.py` | 配置文件模式，仅用标准库：`CONFIG_FILENAME = "geh_settings.json"`；`discover_config` 从工作目录逐级向上找到第一个文件即停止；`load_config` 拒绝未知顶层字段/未知 `prompts` 键/错误类型并报告语法错误行列；`resolve_settings` 合并空值与环境变量：`api_key` 空串回退 `DEEPSEEK_API_KEY`，`base_url`/`model` 空串用内置值，`prompts` 五个键各自独立、空白串不覆盖；`create_template` 在指定工作目录根写模板（不写 `version`），已存在拒绝覆盖，上层有配置时仍写入并返回上层路径；`check_api_key` 用 `urllib` 请求 `<base_url>models`，区分 `ok`/`missing`/`invalid`/`insufficient`/`http_error`/`network`（401/403 判无效、402 判余额不足、非 200 判服务异常、连接/超时判网络不可用）；`check_workspace_config` 在扫描不到配置且结果为 `missing` 或 `invalid` 时自动在工作目录根创建模板，已有配置或其他失败类型不创建；`guide_text` 生成统一中文引导 |

### 2.4 `core/`（领域层，无 IO）

| 模块          | 关键点                                                                                                                                                                                                       |
| ----------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `schema.py` | 数据契约唯一定义点：`ITEMS_KEY` / `EN_KEY` / `ZH_KEY` / `SCORE_KEY` 均为 `Final` 常量，`WordItem` 为 `TypedDict`；`new_item` 初始 `score=None`；`has_score` 判断合法分数（rank 跳过与 clear 统计共用）；`loads_object` 截取最外层 `{}`，兼容模型返回的代码围栏 |
| `store.py`  | `load_items`（空文件视为 `[]`；缺 `items`、`items` 不是对象列表、JSON 语法错统一抛 `ValueError`，保证调用方拿到的一定是 `list[dict]`）、`save_items`（`indent=4`、`ensure_ascii=False`）、`clear_scores`（置 `None` 并返回清除个数）；路径全部由调用方传入             |
| `select.py` | `select_items(items, word_num, pool_num=None)`：`pool_num` 为空取分数最高 N 个；指定则交给 `pick_by_score` 做分数加权不放回抽样，全 0 分退化为等概率，结果统一按分数降序                                                                              |
| `render.py` | `render({"items": [...]})` → 每行 `英文 中文 分数`，作为写故事的 user 消息                                                                                                                                                 |

### 2.5 `llm/`（模型调用层，零内部依赖）

本层只负责“发消息拿文本”，不 import 任何内部包（`core` / `infra` / `flows` 都不依赖），所以与 `infra` 并列最底层：

| 模块           | 关键点                                                                                                                                                                                                                                                                                                                                                                            |
| ------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `client.py`  | 模块级生效配置 `_API_KEY` / `_BASE_URL` / `_MODEL`（初值取 `DEEPSEEK_API_KEY`、`https://api.deepseek.com/`、`deepseek-flash`，与 `infra/config.py` 同步）与 `_client` 单例 `AsyncOpenAI`（`max_retries=2` 让 SDK 退避重试传输类故障：断连/超时/408/409/429/5xx，总尝试 3 次，不重试 4xx）；`configure(api_key, base_url, model)` 更新配置并在变化时丢弃旧客户端；`ask_ai_notool` 使用 `_MODEL`、`stream=False`、`max_tokens=100000`、`tool_choice="none"`、`extra_body={"thinking": {"type": "enabled"}}`，`reasoning_effort` 由调用方给（默认 `high`，故事用 `max`，OCR/打分/翻译用 `low`） |
| `prompts.py` | 五个内置提示词 `ocrer`、`jsoner`、`ranker`、`translator`、`story_maker` 与 `PROMPT_DEFAULTS` 注册表；`_story_maker_source` 是保留的旧版，不对外使用；`configure_prompts(overrides)` 每次先回内置文本再按 key 独立应用非空覆盖（空白串/缺失不覆盖），未知键抛 `ValueError`；`get_prompt(name)` 返回当前生效文本，flows 在调用时读取；提示词里的 JSON 结构说明**必须与 `core/schema.py` 人工同步** |

### 2.6 `flows/`（业务流程层）

**`json_retry.py`**：`ask_json_with_retry`：取 JSON → 校验 `items` 是列表、条数等于 `expected`（`expected=None` 时跳过条数校验，供 OCR 用）→ 执行 `parse` 回调 → 不合格则把模型回答接回**同一对话**要求重发（最多 `max_attempts` 次），捕获 `ValueError` / `KeyError` / `AttributeError`；打分、翻译与 OCR 词条整理共用这一套，只各自提供 `parse`。传输类异常不在此捕获，原样上抛给 SDK 已重试后的结果。它属于编排层的容错策略，因此放在 `flows` 而不是 `llm`——`llm` 不知道“什么算合格的业务 JSON”。

**`ocr.py`**：`dsocr`（读图 → base64 → `ocrer`）是一次模型调用；`aijsoner`（文本 → `jsoner` + `json_object`）走 `ask_json_with_retry`（`parse=_to_words`，缺 `en`/`zh` 触发同对话追问，不再重跑 OCR）；`process_images` 串成两步得到 `score=None` 的新词条；`save_words` 做"读-追加-写"；`recognize_dir` 用信号量并发、`gather(return_exceptions=True)` 收集结果，失败图片打印后跳过，**每张图识别完立即落盘**；`recognize_images` 是入口，无产出返回 `None`。

**`rank.py`**：`_score_batch` 把一批词条交给 `ranker` 打分，`_parse_score` 把分数夹到 1–10 整数；`score_items` 每轮重新 `shuffle` 后按 `BATCH_SIZE` 切组，所有轮次所有组一起入队，成功轮次求平均并 `round(..., 1)`，**一轮都没成功的词条保留原分数**（通常是 `None`，下次补打），且不修改入参；`rank_json` 只挑未打分词条请求并写回；`rank_words` 是对 `words.json` 的薄封装。

**`story.py`**：`draft_story` 用 `render` 拼输入、调 `story_maker`（`reasoning_effort="max"`），文件名 `story_%Y%m%d_%H%M%S{tag}` 再经 `unique_path` 防覆盖；`make_stories` 先 `rank_words()` 补齐分数，每篇**独立选词**，受 `STORY_CONCURRENCY` 限制，`gather(return_exceptions=True)` 让单篇失败不影响其他；`story_to_pdf` 用 `asyncio.to_thread` 并发转 PDF。

**`dictation.py`**：`BOLD_PATTERN = \*\*(.+?)\*\*` 非贪婪匹配加粗片段；`_blank_length` 按可见字符数（不计空白）× `UNDERLINE_RATIO` 计算横线，最少 `MIN_UNDERLINE`；`add_blanks` 在原加粗后追加 `序号.横线`；`dictation` 生成 `_dictation.md`；`_translate` 先对加粗片段去重保序，再走 `ask_json_with_retry` 拿到 `{英文: 中文}`；`_add_zh_blanks` 替换为中文后补横线；`dictation_zh` 写 `_dictation_zh.md` 并转 PDF，返回 `(md, pdf)`。

## 3. 数据契约

```python
class WordItem(TypedDict):
    en: str            # 英文单词 / 短语 / 搭配
    zh: str            # 中文释义
    score: float | None  # 未打分为 None；已打分为多轮平均分（一位小数）
```

词条库文件固定为 `{"items": [WordItem, ...]}`，全项目只有 `data/json/words.json` 一个。

修改字段时必须同步四处：`core/schema.py` 的键名常量 → `store` / `render` / `select` 的使用点 → `llm/prompts.py` 里各提示词的 JSON 结构说明 → `tests/unit/test_schema.py` 等纯函数断言。

### 3.2 配置文件契约

`geh_settings.json` 允许的字段只有 `api_key`、`base_url`、`model`、`prompts`，不写 `version`。`prompts` 只允许 `ocrer`、`jsoner`、`ranker`、`translator`、`story_maker` 五个键；任意层级的未知字段、类型错误都会在读取时抛 `ConfigError`。空字符串语义：`api_key` 空串时读取 `DEEPSEEK_API_KEY`；`base_url`、`model` 空串使用内置值；`prompts` 某键为空串或纯空白时不覆盖该项，非空值按原文使用。模板由 `infra.config.build_template()` 统一生成，字段顺序固定为 `api_key`、`base_url`、`model`、`prompts`。

## 4. 关键设计决策

1. **pdfpecker 懒加载**：业务模块导入时不加载，只有入口启动预检校验依赖或真正转 PDF 时才导入；`tests/integration/test_import_chain.py` 专门断言导入全部模块后 `"pdfpecker" not in sys.modules`，防止有人把 import 挪回顶层。
2. **单事件循环 + 客户端单例**：避免 `AsyncOpenAI` 连接池被反复重建，所有 `asyncio.run` 只在 `__main__` 出现一次。
3. **识别落盘不加锁**：`save_words` 的"读-追加-写"中间没有 `await`，在单个事件循环内不会被其他协程打断；若将来改成多线程或多进程写入，必须自行加锁串行化。
4. **同步阻塞调用进线程**：`md_to_pdf`、`image_to_base64` 都通过 `asyncio.to_thread` 执行，避免卡住事件循环。
5. **路径沙箱**：所有手输路径都经 `ensure_in_workspace`，越界抛 `ValueError` 由上层提示；派生路径一律从 `infra.paths` 取，不在业务层拼字符串。
6. **幂等优先**：打分跳过已有分数、故事名冲突自动追加序号，重复执行不覆盖也不重复付费。
7. **两层容错、职责正交**：传输类故障交给 `AsyncOpenAI(max_retries=2)` 由 SDK 退避重试（不改对话、不重试 4xx）；模型已答但内容不合格由 `flows/json_retry.py` 的 `ask_json_with_retry` 在同一对话里追问（最多 3 次）。两者不叠加；内容 3 次仍不合格即放弃该组，相关词条保持未打分，下次自动补打。
8. **单流程失败不退出**：`interact` 捕获异常打印后回到菜单，交互不中断。

## 5. 并发与容错参数

| 常量                                  | 位置                                                      | 默认                        | 作用                                             |
| ----------------------------------- | ------------------------------------------------------- | ------------------------- | ---------------------------------------------- |
| `IMAGE_CONCURRENCY`                 | `flows/ocr.py`                                          | 50                        | 同时识别的图片数                                       |
| `BATCH_SIZE`                        | `flows/rank.py`                                         | 25                        | 一次打分请求的词条数                                     |
| `ROUNDS`                            | `flows/rank.py`                                         | 3                         | 随机分组打分轮数，决定请求量与稳定性                             |
| `MAX_CONCURRENCY`                   | `flows/rank.py`                                         | 50                        | 同时进行的打分请求数                                     |
| `MAX_ATTEMPTS`                      | `flows/rank.py` / `flows/ocr.py` / `flows/dictation.py` | 3                         | 模型返回内容不合格时同一对话追问的最大尝试次数（含首次）                   |
| `max_retries`                       | `llm/client.py`                                         | 2                         | 传输类故障由 SDK 重试的次数（总尝试 3 次），含退避并遵循 `Retry-After` |
| `STORY_CONCURRENCY`                 | `flows/story.py`                                        | 5                         | 同时生成的故事数上限；篇数超过它时 CLI / Web 入口先要求二次确认          |
| `UNDERLINE_RATIO` / `MIN_UNDERLINE` | `flows/dictation.py`                                    | 0.5 / 4                   | 横线长度比例与最短长度                                    |
| `max_tokens` / `model`              | `llm/client.py`                                         | 100000 / `deepseek-flash` | 模型输出上限与模型名（模型名可由配置覆盖）                     |

遇到接口限流（429）时优先调小三个并发常量；提高 `ROUNDS` 会线性增加打分成本，但能压低单轮噪声。

## 6. 本地开发

### 6.1 环境

```powershell
pip install -r src/requirements.txt
pip install -r requirements-dev.txt   # 可选：跑自动化测试需要 pytest
$env:DEEPSEEK_API_KEY = "sk-xxxx"
python -m src.main_cli      # 命令行入口
python -m src.main_web      # 网页入口，浏览器会自动打开 http://127.0.0.1:8080
```

macOS / Linux 下等价写法：把 `$env:DEEPSEEK_API_KEY = "sk-xxxx"` 换成 `export DEEPSEEK_API_KEY="sk-xxxx"`，命令用 `python3`（`pip` 不可用时用 `python3 -m pip`）。下文命令均以 Windows 为例。

所有命令都在**仓库根目录**执行，且必须用 `-m` 模块方式：`src` 是包根、内部全是相对导入，把入口当脚本直接跑（`python src/main_cli.py`）时 `__package__` 为空，入口会直接提示改用模块方式。同理调试脚本也走 `python -m src.dev.ai`。

### 6.2 自动化测试（默认不需要 API Key）

```powershell
pytest                                   # 默认只跑离线测试（单元 + 集成，推荐）
pytest -m unit                           # 只跑单元测试（等价 pytest tests/unit）
pytest -m integration                    # 只跑集成测试（等价 pytest tests/integration）
pytest tests/unit/test_config.py         # 单文件、单用例可单独运行
pytest tests/live                        # 在线测试（需真实 API Key，人工按需运行）
```

测试按**依赖隔离度与用例间是否相互影响/依赖执行顺序**拆成 `tests/unit`、`tests/integration` 与 `tests/live` 三个目录。前两者不联网、不需要 Key；`tests/live` 会读取真实配置、访问模型服务（可能消耗额度），不写入 `pytest.ini` 的默认 `testpaths`，收集阶段也会在未显式指定时跳过，因此默认 `pytest`、`pytest tests` 都不会收集，必须显式指定 `pytest tests/live`（或该目录下的测试文件）才会执行。`tests/conftest.py` 注入 `openai` / `nicegui` 的 stub 并隔离全局状态（工作目录、提示词覆盖、环境变量），未装依赖也能跑离线测试；`pytest.ini` 注册 `unit` / `integration` / `live` 标记并开启 `--strict-markers`，收集时还会强制校验目录与标记一致（`live` 用例只能放 `tests/live` 且只标 `live`），新增用例漏标或放错目录直接报错。

| 分类 | 判定与运行方式 |
| --- | --- |
| `tests/unit/`（`@pytest.mark.unit`） | 只验证单个模块行为；模型、HTTP、`input` 等外部依赖全部用 monkeypatch/stub/mock 隔离，数据用 `tmp_path` 或夹具自建；用例互不影响、与执行顺序无关，可任意单独运行 |
| `tests/integration/`（`@pytest.mark.integration`） | 验证跨模块协作链路与进程/仓库级契约：真实落盘、全模块导入与 `sys.modules` 状态、工作目录配置校验建模板、全仓库分层与菜单同步；建议按整套运行 |
| `tests/live/`（`@pytest.mark.live`） | 在线测试，人工运行：不隔离外部调用，读取真实配置（仓库根或上级的 `geh_settings.json`，或环境变量 `DEEPSEEK_API_KEY`）访问模型服务，可能消耗额度；依赖已安装正式依赖，不接入默认离线测试与 CI。当前含 1 条 Key 校验冒烟（只查 `/models`，不消耗 token） |

| 文件 | 覆盖内容 |
| --- | --- |
| `tests/unit/test_schema.py` / `test_render.py` / `test_select.py` / `test_rank.py` / `test_dictation_blanks.py` / `test_dictation_zh.py` | 纯函数：词条契约、渲染、选词、分数归一化到 1–10、默写横线长度与序号、中文翻译映射与替换 |
| `tests/unit/test_paths.py` / `test_io.py` / `test_store.py` | `unique_path` 多级冲突、`get_file_object` 自动建目录与追加写、`find_images` 后缀过滤、`find_latest_md` 边界、工作目录沙箱与校验报错、`prepare_workspace`、`save/load` 往返与畸形词条库、`clear_scores` |
| `tests/unit/test_config.py` | 模板字段与拒绝覆盖、配置解析与未知字段/类型报错、`base_url`/`model` 规范化、空值合并、向上查找、Key 判定（假 `urlopen` 覆盖 HTTP/网络分支）、引导文案 |
| `tests/unit/test_cli.py` / `test_preflight.py` / `test_prompts.py` / `test_json_retry.py` | 输入归一化与篇数二次确认、依赖预检与失败退出、提示词按 key 覆盖与未知键、`ask_json_with_retry` 的追问重试/条数校验/耗尽（mock 模型） |
| `tests/integration/test_import_chain.py` | 四个业务包下所有模块加 `src.main_cli`、`src.main_web` 两个入口都能导入；导入后没把 `pdfpecker` 拖进来（懒加载未被破坏） |
| `tests/integration/test_ocr_flow.py` / `test_dictation_flows.py` | OCR 落盘与 `save_words` 追加写入、空图片目录不发请求；默写版与中文默写版落盘及 PDF 调用 |
| `tests/integration/test_workspace_config.py` | 工作目录配置校验链路：无配置按失败类型决定是否自动生成模板、已有配置不被改动、模板写入失败提示 |
| `tests/integration/test_menu.py` / `test_layers.py` | `main_cli` 菜单三处同步；依赖方向禁止反向依赖、`flows` 横向依赖必须在 `FLOWS_WHITELIST` 中（`--strict-layers` 仅为兼容旧命令保留） |
| `tests/integration/test_public_api.py` | 公开接口契约：每个模块都定义完整的 `__all__`（无重复、无私有名、无不存在的名称），跨模块只能导入目标 `__all__` 中的公开名称，禁止私有名称与星号导入 |
| `tests/live/test_live_api.py` | 在线回归：用真实配置调用 `/models` 校验 Key 可用；缺 Key 或配置非法时直接失败并提示配置路径或环境变量 |

注意离线测试（`unit` / `integration`）中的模型调用均被 mock/stub 替换；`tests/live/` 不做替换、需要人工运行，真实 OCR、打分、写故事、翻译链路回归仍可结合 `src/dev/` 手动查看输出。

### 6.3 手动调试脚本（会真实调用模型）

| 脚本                        | 验证内容                                     |
| ------------------------- | ---------------------------------------- |
| `src/dev/ai.py`           | 模型连通性与 `ask_ai_notool` 基本调用              |
| `src/dev/dsocr.py`        | 识别同目录 `test.jpg`                         |
| `src/dev/word_jsoner.py`  | 用 `samples.SAMPLE_OCR_TEXT` 验证拆词 JSON 输出 |
| `src/dev/samples.py`      | `word_jsoner` 使用的样例笔记文本                   |

`src/dev/` 下三个脚本都在仓库根目录用 `python -m src.dev.<名字>` 运行，且都需要先设置 `DEEPSEEK_API_KEY`；`samples.py` 只是 `word_jsoner` 使用的样例数据。`src/dev/` 与离线测试（`tests/unit`、`tests/integration`）的分工是：后者不需要 Key、可重复跑，前者要真实调用模型、只用来人工看输出；`tests/live/` 同样需要 Key、由人工显式运行。


## 7. 扩展指南

**新增一个菜单流程**

1. 在 `flows/` 对应文件（或新文件）实现入口，输入校验用 `infra/cli.py`，路径用 `infra/paths.py` 派生；
2. `main_cli.py` 的 `MENU` 与 `CHOICES` 同时加编号；
3. `run_choice` 增加分支，只做"取输入 + 调用入口"，异常交给 `interact` 统一兜底；
4. 若产生新文件，一律落在 `output/`，且遵守沙箱校验；
5. 跑 `pytest`。

**新增一次模型调用**

- 提示词写在 `llm/prompts.py`，JSON 契约与 `core/schema.py` 对齐；
- 纯文本输出用 `ask_ai_notool`（`llm/client.py`）；需要结构化结果用 `flows/json_retry.py` 的 `ask_json_with_retry`（提供 `parse` 回调，让条数与字段校验统一）；
- 批量并发用 `Semaphore` 控并发，用 `gather(..., return_exceptions=True)` 收集结果，别在业务里手写重试循环；传输故障交给 SDK（`max_retries=2`），内容不合格交给 `ask_json_with_retry`。

**调整打分口径**

只改 `ranker` 提示词即可，分数解析在 `_parse_score` 中固定夹到 1–10；若想扩大分数区间，需同步修改提示词、`_parse_score` 与用户文档。

**调整故事篇幅**

改 `story_maker`（注意：`_story_maker_source` 是历史保留版本，改了不生效）。

**新增工作目录子目录**

只在 `infra/paths.py` 增加派生函数，并在 `ask_workspace` 里按需 `makedirs`；不要在业务层拼路径。

## 8. 代码约定

- 每个文件首行 `# Copyright (C) 2026 Mason 朱懿`。
- docstring 用中文说明"做什么、返回什么"；注释解释"为什么"，不复述代码。
- 保留完整类型注解（`list[WordItem]`、`str | None` 等），`mypy` 友好。
- 文件读写只走 `infra.io` / `infra.paths`，业务层不直接 `open()`；所有路径必须先过沙箱校验。
- 常量集中放在模块顶部、全大写，并注释其对性能或成本的影响。
- 不要为了"顺手"打破依赖方向；确需 `flows` 横向依赖时，显式加入 `FLOWS_WHITELIST` 并说明理由。

## 9. 已知边界

- **识别只追加不去重**：同一批图片重复识别会产生重复词条，需要去重得另写逻辑。
- **全局单工作目录**：`_WORKSPACE` 是进程级状态，一个进程同时只能处理一个工作目录；Web 端运行中会拒绝切换（`on_set_workspace` 检查 `_RUNNING`），`main_cli.py` 只在开头设置一次，换目录需重启。
- **单库单文件**：所有词条都在 `words.json`，词条量大时全量读写会成为瓶颈。
- **多轮打分成本**：`ROUNDS=3` 意味着约 3 倍请求量，词条多时耗时与费用明显。
- **模型链路以手动验证为主**：离线测试（`tests/` 的 `unit` / `integration`）只覆盖纯函数、基础设施与隔离后的解析/容错逻辑；`tests/live/` 目前只有 Key 校验冒烟，真实 OCR / 打分 / 写故事 / 翻译回归仍需人工运行 `tests/live` 扩展用例或 `src/dev/` 下的脚本。

## 10. 许可

AGPL-3.0，详见仓库根目录 [LICENSE](../LICENSE)。Copyright (C) 2026 Mason 朱懿。
