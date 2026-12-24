# 0012 写故事后追问词汇清单并落盘复用

- 状态：已采纳
- 日期：2026-12-24

## 背景

写故事时模型按提示把词条加粗，但程序此前只把整篇回答当纯文本落盘，无法确认加粗内容是否来自给定词条、词形变化后对应哪一条；中文默写版（`dictation_zh`）还要再花一次模型调用逐段翻译，同一批加粗词汇被反复处理。我们希望写故事时就得到一份逐处加粗的词汇清单（英文 + 结合语境的中文），既能核对加粗是否完整，也能让中文默写版直接复用译文。

## 选项与取舍

- **同一次回答里附清单（拒绝）**：只能改成让模型直接输出 JSON 或混杂格式，故事正文的 Markdown 可读性与「只输出 Markdown」约束都会被破坏；校验失败时也没有独立的追问轮次。
- **写完后另存独立 json，第二轮在同一对话追问（采纳）**：第一轮故事照旧落盘 md；随后在消息历史里追加 `assistant` 故事与固定提示词 `STORY_VOCAB_PROMPT`，要求模型按加粗出现顺序逐次输出 `{"items": [{"en", "zh"}]}`。JSON 文件按故事 md 同主名 `.vocab.json` 落盘，不新增目录；校验复用 `ask_json_with_retry` 的条数与 `expected_en` 对应检查，不合格按既有方式在同一对话追问重发。
- **按表达去重 vs 逐次出现（采纳逐次出现）**：同一英文在不同语境可能是不同意思（如 `run` 分别指竞选、经营、刊登），去重后只能留一个译文，中文默写版复用时无法区分语境；逐次列出虽然清单更长，但顺序、条数与正文加粗一一对应，复用与校验都更直接。
- **清单提示词可配置 vs 固定内置（采纳固定内置）**：清单格式是程序严格校验的契约，允许用户在 `geh_settings.json` 覆盖会破坏契约且报错难定位；保持现有 `prompts` 六键配置不变，提示词放在 `llm/prompts.py` 的公开常量里。
- **校验失败保留故事 md、不写 json（采纳）**：故事第一轮已经付费生成并落盘，删掉可惜；但该篇仍按失败处理、不写清单也不转 PDF，让调用方与用户明确知道这篇不完整。
- **中文默写版复用清单（采纳，缺失回退）**：清单与当前加粗序列逐项匹配时直接使用译文、省去一次模型调用；清单缺失、损坏或故事被手动改动导致对不上时，整体回退到原先逐段翻译流程，保证老故事与手工编辑仍可用。

## 决定

- `llm/prompts.py` 新增固定内置常量 `STORY_VOCAB_PROMPT`（不进 `PROMPT_DEFAULTS`）。
- `flows/story.py` 在故事落盘后追加第二轮对话，经 `ask_json_with_retry` 严格校验：条数、顺序、每项 `en` 与正文加粗一致（忽略首尾空白与大小写）、`zh` 非空；通过后写 `.vocab.json`。无加粗时跳过请求并写空 `items`。
- 清单路径统一由 `infra/paths.py` 的 `vocab_json_path(md_path)` 派生：同目录同主名加 `.vocab.json`，随故事文件名唯一化。
- `flows/dictation.py` 的 `dictation_zh` 先尝试读取同名 `.vocab.json` 并按加粗出现序列核对，匹配则复用其中文并跳过 `translator`，否则回退原翻译路径。
- `flows.story` 通过白名单复用 `flows.dictation` 的 `BOLD_PATTERN` 与 `MAX_ATTEMPTS`，以及 `flows.json_retry` 的重发机制；白名单与 `CONVENTIONS.md` C1.3 同步登记。

## 后果

- 每篇带加粗的故事多一次模型请求（第二轮），但中文默写版在清单可用时省去一次翻译请求；第二轮与第一轮共享 system + user 前缀，利于前缀缓存。
- 校验只比较 `en` 序列，`en` 完全相同的重复加粗若模型调换顺序无法被程序察觉（两处都是同一个英文）；中文是否贴合语境仍靠提示词约束与人工抽检。
- 第二轮最终失败时磁盘上会留下故事 md 但没有 `.vocab.json` 与 PDF；日志与界面会记录该篇失败。
- 旧故事没有 `.vocab.json`，中文默写版照旧走模型翻译，行为不变。

## 验证

- `tests/unit/flows/test_story_private.py`：`_parse_vocab` 只保留 `en/zh` 并拒绝空字段。
- `tests/integration/flows/test_story_flow.py`：第二轮消息结构与落盘、缺项/多项/顺序错/改写/空译文触发追问重发、重发耗尽保留故事 md 不写 json、无加粗写空清单。
- `tests/unit/flows/test_dictation_zh_private.py` 与 `tests/integration/flows/test_dictation_flows.py`：同名 `.vocab.json` 逐处复用、缺失或条数/英文不匹配时回退翻译。
- `tests/integration/flows/test_model_chain.py`：真实故事样本配逐次词汇清单落盘。
- `tests/unit/infra/test_paths.py` 与 `tests/unit/llm/test_prompts.py`：`.vocab.json` 路径派生、固定提示词不可配置。
