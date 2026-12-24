# llm/ —— 模型调用层（零内部依赖）

> 导航：[src 总览](../README.md)｜[项目规范](../../docs/CONVENTIONS.md)｜[开发者手册](../../docs/DEVELOPER.md)

分层位置：**第 0 层**，与 `infra/` 并列最底层。本层不 import 任何内部包（`core` / `infra` / `flows` 一律不依赖），只负责“发消息拿文本”：不知道词条结构，也不判断模型回答的业务内容是否合格——**内容容错在 `flows/json_retry.py`**，传输重试在 SDK。

## 模块一览

| 模块 | 职责（与模块 docstring 同源） | 公开接口 |
| --- | --- | --- |
| `client.py` | 模型客户端：进程级生效配置与 `AsyncOpenAI` 单例，负责发消息拿文本和图片转 base64 | `configure`、`ask_ai_notool`、`image_to_base64` |
| `prompts.py` | 提示词注册表：六个可配置内置提示词、写故事后的固定词汇清单提示词，以及按 key 独立覆盖的配置入口 | `PROMPT_DEFAULTS`、`STORY_NAMES`、`STORY_NAME_SAMPLE`、`STORY_NAMES_PLACEHOLDER`、`STORY_VOCAB_PROMPT`、`ocrer`、`jsoner`、`ranker`、`translator`、`story_maker`、`writing_picker`、`build_story_messages`、`configure_prompts`、`get_prompt` |

## 逐模块要点

### `client.py`

- 模块级生效配置 `_API_KEY` / `_BASE_URL` / `_MODEL`（初值取环境变量 `DEEPSEEK_API_KEY`、`https://api.deepseek.com/`、`deepseek-flash`，与 `infra/config.py` 的默认值保持同步）与 `_client` 单例 `AsyncOpenAI`；它们都是私有名称，外部只经 `configure` 改配置、经 `ask_ai_notool` 发请求。
- `_client` 构造时 `max_retries=2`：让 SDK 退避重试传输类故障（断连、超时、408/409/429/5xx，总尝试 3 次，**不重试 4xx**）。
- `configure(api_key, base_url, model)` 更新配置，任一项变化时丢弃旧客户端，下次调用重建。
- `ask_ai_notool` 固定 `stream=False`、`max_tokens=100000`、`tool_choice="none"`、`extra_body={"thinking": {"type": "enabled"}}`；`reasoning_effort` 由调用方给（默认 `high`，故事用 `max`，OCR / 打分 / 翻译用 `low`）。
- `image_to_base64(image_path)` 读图转 base64，供多模态消息使用。

### `prompts.py`

- 六个内置提示词 `ocrer`、`jsoner`、`ranker`、`translator`、`story_maker`、`writing_picker` 与注册表 `PROMPT_DEFAULTS`；`jsoner` 明确把词典版面换行当折行、被断开的意群要合并，`translator` 的输入每项带 `context` 段落并据此区分同一英文的不同含义，`story_maker` 要求故事里所有人物姓名优先从用户消息给出的名单中选取、不必把名单里的人名全部用上，确有必要时允许模型自行新增名字；内置 `story_maker` 不含占位符，名单由 `build_story_messages` 每次从 `STORY_NAMES` 候选池（共 17 个：Lucy、Helen、Ray、Mason、Triston、Clerence、Tina、Sugar、Jennifer、Landonge、Mark、Steven、Sunny、Juli、Bryce、Jenny、Nick）随机抽 `STORY_NAME_SAMPLE`（6）个放进 user 消息开头，system 文本保持固定以利用前缀缓存；自定义覆盖若仍含 `{names}` 占位符则按旧行为替换进 system 且不重复注入 user；`writing_picker` 要求模型只输出有用词条的 `en/tag`（不输出 `zh`）、允许丢弃词条，且 `tag` 只能是 `practical`、`continuation`、`both` 之一。
- `STORY_VOCAB_PROMPT` 是写故事后第二轮追问的固定提示词（不属于 `PROMPT_DEFAULTS`，不能在配置里覆盖）：要求模型按故事中加粗出现顺序逐次输出 `{"items": [{"en", "zh"}]}`，`en` 与加粗原文一致，`zh` 结合语境并优先沿用最初词条给的释义；清单格式由 `flows.story` 严格校验，固定内置避免自定义提示词破坏契约。
- `_story_maker_source` 是保留的旧版文本，不对外使用，改了不影响生成结果。
- `configure_prompts(overrides)` 每次先回内置文本，再按 key 独立应用非空覆盖（空白串或缺键不覆盖），未知键抛 `ValueError`。
- `get_prompt(name)` 返回当前生效文本；`flows` 在每次调用时读取，所以配置可以随时切换。
- 提示词里的 JSON 结构说明**必须与 `core/schema.py` 人工同步**（`tests/unit/llm/test_prompts.py` 与类型标注是最后的防线）。
- **新增提示词要同步四处**：在 `prompts.py` 加文本常量、列入 `__all__`、登记 `PROMPT_DEFAULTS`；在 `infra/config.py` 的 `PROMPT_KEYS` 加同名键（漏加则配置里覆盖会被判未知字段、模板不生成；两份清单不一致时启动即抛 `ValueError`）；调用处用 `get_prompt("名称")`；更新 `docs/DEVELOPER.md` 与 `docs/USER.md` 里的键清单与数量说法。

## 边界与不做的事

- 不判断“模型答得对不对”：不解析 JSON 业务字段、不做条数校验、不做追问重试。
- 不读配置文件、不扫描工作目录（那是 `infra/config.py` 与入口的职责）；这里只接受 `configure` 传入的参数。
- 不 import `infra`，所以默认值与 `infra/config.py` 是**两份人工同步的常量**，改一处要改两处。

## 相关测试

测试覆盖内容以 [测试指南 · 测试文件清单](../../tests/README.md#5-测试文件清单) 为准，这里只列本包相关的测试文件：

- `tests/unit/llm/test_prompts.py`
- `tests/integration/llm/test_client_logging_private.py`
- `tests/integration/contracts/test_verify_import_chain.py`
