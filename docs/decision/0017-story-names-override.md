# 0017 故事人名候选池由 settings 完全替换

- **状态**：已采纳
- **日期**：2026-12-26

## 背景

故事人名原先只能改代码里的 `STORY_NAMES` 常量，用户想让故事固定使用自己设定的人物（如系列故事主角、特定英文名）时必须动源码；而 `prompts.story_maker` 只能覆盖 system 文本，按 [决策 0011](0011-stable-story-system-prompt.md) 名单由 user 消息注入，改提示词无法替换候选池。

## 选项与取舍

- **保持代码常量**：零改动，但每次换名字都要改源码并重新分发，违背配置文件集中覆盖的定位。
- **在提示词覆盖里写死人名**：借用现有 `prompts` 字段，但内置提示词要求“人物从用户消息给出的名单中选”，自定义提示词里写死的名字会与 user 消息注入的随机名单并存或冲突；若用 `{names}` 占位符，候选池仍来自内置常量。
- **顶层 `story_names` 完全替换（选择）**：与 `prompts` 解耦，配置文件声明候选池，入口应用后由抽样统一读取；空数组回退内置，不破坏既有配置与缓存稳定性。代价是用户名单少于 6 个时每篇故事只用名单内的名字（抽 `min(6, len)`），不再从内置池补齐。

## 决定

`geh_settings.json` 新增顶层 `story_names`（非空字符串数组），非空时完全替换内置 `STORY_NAMES` 候选池，去首尾空白、去重保序；空数组或缺失回退内置。`llm/prompts.py` 持有生效名单并提供 `configure_story_names` / `get_story_names`，CLI 与 Web 入口在 `_apply_settings` 中同步应用；`flows/story.py` 从生效名单抽样，最多取 `STORY_NAME_SAMPLE` 个。

## 后果

- 用户无需改代码即可固定故事人物；旧配置文件不含该字段时行为完全不变。
- 配置校验更严格：`story_names` 类型错误或含空白字符串项会在 `load_config` 阶段报 `ConfigError`。
- 候选池是全局生效状态，与提示词覆盖一样由入口在选定工作目录后应用，并由测试夹具逐用例复位。

## 验证

- `tests/unit/infra/test_config.py`：模板字段、空数组回退、去空白去重与畸形内容拒绝。
- `tests/unit/llm/test_prompts.py`：完全替换、空序列回退内置、不修改内置常量、重复调用无残留。
- `tests/integration/flows/test_story_flow.py`：`draft_story` 的抽样范围与 user 消息只使用覆盖名单，少于 6 个时不报错。
- `tests/integration/app/test_cli_menu.py`：CLI 与 Web 入口均把 `settings.story_names` 应用到提示词模块。
