# flows/ —— 业务流程层

> 导航：[src 总览](../README.md)｜[项目规范](../../docs/CONVENTIONS.md)｜[开发者手册](../../docs/DEVELOPER.md)｜并发参数表见[开发者手册 · 并发与容错参数](../../docs/DEVELOPER.md#5-并发与容错参数)

分层位置：**第 2 层**，可依赖 `core` / `infra` / `llm`，被两个入口调用；本包不 import 入口模块（`main_cli` / `main_web`）。

同层横向依赖必须列入 `FLOWS_WHITELIST` 并写明理由，清单与规则见[项目规范 C1.3](../../docs/CONVENTIONS.md#c1-单向依赖不得反向)。

## 模块一览

| 模块 | 职责（与模块 docstring 同源） | 公开接口 |
| --- | --- | --- |
| `json_retry.py` | 结构化 JSON 调用的容错：结构、条数或词条对应不合格时，把回答接回同一对话追问重发 | `ask_json_with_retry` |
| `ocr.py` | 图片识别流程：图片 → 文字 → 词条 → 写入该图片同名的词条 json | `IMAGE_CONCURRENCY`、`MAX_ATTEMPTS`、`dsocr`、`aijsoner`、`process_images`、`recognize_dir`、`recognize_images` |
| `rank.py` | 词条打分：汇总全部图片词条文件后全局随机分组，每批打 1–10 分，多轮取平均并写回各自文件 | `BATCH_SIZE`、`ROUNDS`、`MAX_CONCURRENCY`、`MAX_ATTEMPTS`、`score_items`、`rank_json`、`rank_library` |
| `story.py` | 批量生成英语小故事：选词 → 调模型写作并生成词汇清单 → 落盘 md/json → 转 PDF | `STORY_CONCURRENCY`、`draft_story`、`make_stories`、`story_to_pdf` |
| `dictation.py` | 默写版生成：把故事里的加粗短语挖成横线（英文版），或换成中文并补横线（中文版） | `BOLD_PATTERN`、`UNDERLINE_RATIO`、`MIN_UNDERLINE`、`MAX_ATTEMPTS`、`add_blanks`、`dictation`、`dictation_zh` |
| `writing_picker.py` | 写作表达整理：按页给未打标签的词条打标签并落盘，再按标签生成两列对照 md 与 PDF | `MAX_ATTEMPTS`、`PICK_CONCURRENCY`、`tag_page`、`tag_library`、`build_markdown`、`writing_to_pdf` |

## 逐模块要点

### `json_retry.py`

- `ask_json_with_retry(messages, expected, what, fields, max_attempts, parse, expected_en=None, reasoning_effort="low")`：取 JSON → 校验 `items` 是列表、条数等于 `expected`（`expected=None` 时跳过条数校验，供 OCR 与写作打标签用）→ 给了 `expected_en` 时再逐项校验返回的 `en` 与输入一致（拆分、改写、重排即判不合格，比较时忽略首尾空白与大小写）→ 执行 `parse` 回调 → 不合格则把模型回答接回**同一对话**要求重发，最多 `max_attempts` 次；捕获 `ValueError` / `KeyError` / `AttributeError`。`reasoning_effort` 透传给模型调用（默认 `low`，写作打标签用 `max`）。
- 打分、翻译、OCR 词条整理与写作打标签共用这一套，各自只提供 `parse`。
- **传输类异常不在这里捕获**，原样上抛给 SDK 已重试后的结果。
- 它属于编排层的容错策略，因此放在 `flows` 而不是 `llm`——`llm` 不知道“什么算合格的业务 JSON”。

### `ocr.py`

- `dsocr(image_path)`：读图 → base64 → `ocrer`，是一次模型调用。
- `aijsoner(text)`：文本 → `jsoner` + `json_object`，走 `ask_json_with_retry`（`parse` 是私有的 `_to_words`，缺 `en` / `zh` 触发同对话追问，不重跑 OCR）；`jsoner` 提示词要求把词典版面换行当折行，被换行断开的意群合并成一项。
- `process_images(picpath)` 串成两步，得到 `score=None` 的新词条。
- 每张图片写一个同名 json（`a.jpg` → `data/json/a.json`），识别完**立即落盘**；中间没有 `await`，单事件循环内不会被其他协程打断（改成多线程写入时必须自己加锁）。
- 同名 json 已存在时直接跳过，不调模型；同一目录里主名相同、后缀不同的图片（`a.jpg` 与 `a.png`）按路径排序后一个接一个追加 `_2`、`_3`，保证一张图一个文件（私有 `_target_paths`）。
- `recognize_dir(image_dir, out_dir)` 用信号量控并发、`gather(return_exceptions=True)` 收集结果，失败图片记录后跳过。
- `recognize_images()` 是入口：词条库里仍没有任何词条时返回 `None`，否则返回词条库目录 `data/json`（全部跳过时已有词条可继续打分与写故事）。

### `rank.py`

- 私有 `_score_batch` 把一批词条交给 `ranker`；私有 `_parse_score` 把分数夹到 1–10 整数。
- `score_items(items)`：每轮重新 `shuffle` 后按 `BATCH_SIZE` 切组，所有轮次所有组一起入队，成功轮次求平均并 `round(..., 1)`；**一轮都没成功的词条保留原分数**（通常是 `None`，下次补打），且不修改入参。
- `rank_json(sourecjsonpath)` 针对单个词条文件：只挑未打分词条请求并写回。
- `rank_library()` 是入口：先 `load_library` 把 `data/json` 下全部图片词条汇总成一个全局列表（`refs` 记住每条来自哪个文件、第几条），只挑未打分的词条交给 `score_items`；因为打乱发生在汇总后的全局列表上，分组会跨文件混合、不局限于单张图片；分数按来源写回各自文件，返回汇总后的全部词条。

### `story.py`

- `draft_story(top_items, tag="")` 用 `render` 拼输入、从 `STORY_NAMES` 随机抽 `STORY_NAME_SAMPLE` 个名字交给 `build_story_messages` 放进 user 消息（每次只给 6 个，整份名单不进提示词，system 保持固定）、调模型（`reasoning_effort="max"`）；落盘到 `output/md`，文件名 `story_%Y%m%d_%H%M%S{tag}` 再经 `unique_path` 防覆盖。
- 故事落盘后在同一消息历史追加 `assistant` 故事与 `user` 固定提示词 `STORY_VOCAB_PROMPT`，再调模型输出词汇清单 JSON（私有 `_request_vocab` 走 `ask_json_with_retry`，`parse` 由 `_parse_vocab(items, bold_words)` 做完整校验）：要求逐处一一对应，条数不符、缺项/多项、顺序错、改写、空译文、空英文都判不合格；`_collect_vocab_problems` 会一次收集全部问题并合为一条 `ValueError`，让模型在同一轮纠正消息里看到所有问题并一次改完，在同一对话追问重发最多 3 次；仍不合格则该篇抛错，但已保存的故事 md 保留、不写 `.vocab.json`、不进 PDF 转换。通过后把 `{"items": [{"en", "zh"}]}` 写到同目录同主名的 `.vocab.json`（路径由 `infra.paths.vocab_json_path` 派生）；故事里没有加粗时跳过第二轮，写空 `items` 清单。
- `make_stories(word_num, pool_num=None, ...)` 先 `rank_library()` 拿运行时汇总的全量词条并补齐分数，每篇在这个全局列表上**独立选词**（跨文件，不受单张图片限制），受 `STORY_CONCURRENCY` 限制，`gather(return_exceptions=True)` 让单篇失败不影响其他。
- `story_to_pdf(...)` 用 `asyncio.to_thread` 并发转 PDF。

### `dictation.py`

- `BOLD_PATTERN = \*\*(.+?)\*\*` 非贪婪匹配加粗片段。
- 私有 `_blank_length` 按可见字符数（不计空白）× `UNDERLINE_RATIO` 计算横线长度，最少 `MIN_UNDERLINE`；`add_blanks(text)` 在原加粗后追加“序号.横线”。
- `dictation(md_path)` 在 `output/md` 生成 `_dictation.md`。
- 私有 `_context_of` 取加粗片段所在段落作为语境（空行分段）；`_bold_entries` 按出现顺序给出 `(英文, 语境)`；私有 `_load_vocab_zh` 优先读取故事同名的 `.vocab.json`（按加粗出现序列逐项核对条数、`en` 与 `zh`，忽略首尾空白与大小写），读到匹配清单就直接复用译文、不调模型；清单缺失/损坏/对不上时回退翻译：同段落内同短语去重后交给 `_translate`，请求项是 `{"en", "context"}`，走 `ask_json_with_retry` 并带 `expected_en` 校验，拿到 `{(英文, 语境): 中文}`；私有 `_add_zh_blanks(text, translations)` 按出现位置把每条加粗替换成对应顺序的中文译文后补横线——同一个英文在不同段落里各用各自语境的译文（避免 `run` 一律译成“经营”）。
- `dictation_zh(md_path)` 在 `output/md` 写 `_dictation_zh.md` 并转 PDF（PDF 落在 `output/pdf`），返回 `(md, pdf)`。

### `writing_picker.py`

- `tag_page(items)` 把一页词条（仅 `en/zh`，不含分数与已有标签）交给 `writing_picker` 提示词，走 `ask_json_with_retry` 且不要求条数/顺序一一对应（`expected=None`、不传 `expected_en`，`reasoning_effort="max"`）；模型只输出有用词条的 `en/tag`（不输出 `zh`）、允许丢弃词条，`parse` 校验 `en` 在输入范围内（忽略首尾空白与大小写）、同一 `en` 标签不冲突、`tag` 经 `normalize_tag` 规范化后只能是 `practical`/`continuation`/`both`（`unimportant` 仅由本地丢弃生成，不接受模型显式返回），非空输入返回空 `items` 会触发追问，未返回的词条在本地记为 `unimportant`，`en/zh` 始终用本地词条。
- `tag_library()` 按页收集未打标签的词条（每页一组、每批只请求一次，不做多轮重复请求），信号量控并发、`gather(return_exceptions=True)` 跳过失败页；写回前校验返回标签数与待打标签数一致，异常或长度不符的页面跳过且不写盘；成功后把标签写回各自 json（`tag` 字段）并保存，已有合法标签的跳过，重跑不重复付费。
- `build_markdown(items)` 生成一份 md：应用文与读后续写各一个四列表格（等价于两列，每列中英文左/右对齐）；`both` 同时进入两个章节不单独成节，`unimportant` 不展示；同章节内相同 `(en, zh)` 去重，标签读取经 `normalize_tag` 归一化，单元格转义 `|`、换行与 HTML 特殊字符；无内容时返回空串。
- `writing_to_pdf()` 串起打标签、落盘 `output/md/writing_时间戳.md`（`unique_path` 防覆盖）并调用 `md_to_pdf` 传入 `infra.pdf.WRITING_STYLE_SHEET` 两列表格样式转 PDF；无可整理内容或词条库为空时返回 `None` 不落盘。

## 边界与不做的事

- 不解析菜单输入、不做交互确认（那在 `infra/cli.py` 与入口里）。
- 不直接 `open()`：文件读写只走 `infra.io` / `infra.paths`，路径全部从 `infra.paths` 派生。
- 不自行重试传输故障：传输类交给 `llm/client.py` 的 `max_retries=2`，内容不合格交给 `ask_json_with_retry`，两者不叠加。

## 相关测试

测试覆盖内容以 [测试指南 · 测试文件清单](../../tests/README.md#5-测试文件清单) 为准，这里只列本包相关的测试文件：

- `tests/unit/flows/test_json_retry.py`
- `tests/unit/flows/test_rank.py`、`tests/unit/flows/test_rank_private.py`
- `tests/unit/flows/test_dictation_blanks.py`、`tests/unit/flows/test_dictation_blanks_private.py`、`tests/unit/flows/test_dictation_zh_private.py`
- `tests/unit/flows/test_story_private.py`
- `tests/integration/flows/test_ocr_flow.py`、`tests/integration/flows/test_dictation_flows.py`
- `tests/integration/flows/test_story_flow.py`
- `tests/unit/flows/test_writing_picker.py`、`tests/unit/flows/test_writing_picker_private.py`、`tests/integration/flows/test_writing_picker_flow.py`
