# 0011 写故事时保持 system 提示词稳定

- 状态：已采纳
- 日期：2026-12-24

## 背景

`story_maker` 每次写故事会从 `STORY_NAMES` 随机抽 6 个人名。原先人名填进 system 提示词的 `{names}` 占位符，导致每次请求的 system 消息都不同；模型客户端已经在记录 `prompt_cache_hit_tokens` / `prompt_cache_miss_tokens`，system 每次都变会让这段前缀无法命中缓存。

## 选项与取舍

- **保持现状**：改动最小，但每次写故事的 system 前缀都不同，缓存无法复用。
- **把名单移到 user 消息（采纳）**：system 固定为内置 `story_maker` 文本，本次抽到的名单与词条列表一起放进 user 消息；所有故事请求共享同一段 system 前缀。代价是消息结构变化，可能轻微影响模型输出，需要在线样本回归。
- **另起一个固定提示词专门放名单**：仍然每次变化，且多一段重复规则，不解决前缀稳定问题。

## 决定

- 内置 `story_maker` 的 `##Character Names` 改为引用“用户消息里给出的名单”，文本中不再包含 `{names}` 占位符。
- 新增 `build_story_messages(names, text)`：system 使用当前 `story_maker` 文本，人名名单放在 user 消息开头。
- 兼容自定义提示词：若用户覆盖的 `story_maker` 仍含 `{names}` 占位符，按旧行为替换进 system，且不再往 user 消息重复注入名单；没有占位符时名单放 user 消息。

## 后果

- 内置提示词下 system 前缀稳定，利于前缀缓存；`draft_story` 不再自行拼消息。
- `build_story_prompt` 被 `build_story_messages` 取代，公开接口、测试与文档同步更新。
- 自定义提示词若依赖 `{names}`，行为保持兼容；不依赖占位符的自定义提示词会收到带名单的 user 消息。

## 验证

- `tests/unit/llm/test_prompts.py` 覆盖内置文本不含占位符、名单只进 user、system 不随人名变化、自定义提示词有/无占位符两条路径。
- `tests/integration/flows/test_story_flow.py` 断言实际调用模型时 system 固定、user 含当次抽到的 6 个名字。
- 上线前用 `tests/live` 或 `src/dev` 跑一次真实故事样本，确认人名约束与输出格式没有退化。
