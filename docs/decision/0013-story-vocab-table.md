# 0013 故事词汇清单以表格附在故事末尾

- 状态：已采纳
- 日期：2026-12-24

## 背景

[0012](0012-story-vocab-checklist.md) 已让写故事后追问逐处词汇清单并落盘复用，但这份清单只供程序读取，用户打开故事 md 或 PDF 看不到；复习时还需要对照另一个文件。写作表达整理已经有一套成熟的中文 / English 四列对照表格版式与 PDF 样式，故事末尾的词汇清单希望直接复用这套视觉效果。

## 选项与取舍

- **只保留独立数据 json（拒绝）**：故事 md/PDF 仍是纯正文，用户看不到词汇清单；打印或手机查看时无法直接在故事后复习词汇。
- **把词汇清单表格附在故事 md 末尾（采纳）**：故事正文之后追加 `## 词汇清单（N 条）` 与四列表格，PDF 由 `story_` 文件名自动套表格样式；故事数据 json 保持原样继续作为默写版的纯原文来源与机器可读数据源。逐处全列而非去重的理由见 [0012](0012-story-vocab-checklist.md)。
- **表格渲染下沉到 `core.render.markdown_table`（采纳）**：格式转换是纯文本逻辑，放到 core 让 `flows.story` 与 `flows.writing_picker` 共用同一函数，避免 `story → writing_picker` 的横向依赖，也避免两处表格样式各自演化。
- **PDF 仅表格套用写作样式 vs 整篇套用（采纳仅表格）**：把表格 CSS 拆为 `infra.pdf.TABLE_STYLE_SHEET`，`WRITING_STYLE_SHEET` 保留为标题样式加表格样式；`story_` 文件只自动套 `TABLE_STYLE_SHEET`，表格外观与写作表达一致且不改变故事标题与正文排版。
- **默写版防泄题：解析 md 剥离表格 vs 直接读纯原文（采纳后者）**：故事 md 末尾带词汇表，若默写版从 md 读取再剥离表格，一旦标题或表格结构被人改动就可能误删正文或泄露答案；改为故事数据 json 同时保存纯故事原文，默写版直接读原文，不解析带表格的 md。

## 决定

- 故事词汇清单以四列表格追加在故事 md 末尾，PDF 仅对表格套用与写作表达一致的样式；表格渲染下沉 `core.render`，故事与写作表达共用。
- 纯故事原文与清单一起保存在同主名故事数据 json 中，默写版从该 json 读取原文，避免从带表格的 md 剥离。当前路径与字段契约见[开发者手册 · 数据契约](../DEVELOPER.md#3-数据契约)，实现与版式细节见 `core.render.append_story_vocab_section` 与 `infra.pdf.md_to_pdf` 的模块内文档。

## 后果

- 故事 md 与 PDF 末尾会多出词汇表，用户可以直接在故事后复习；PDF 表格与写作表达整理外观一致，故事标题与正文排版不变。
- 旧故事 md 没有词汇表，也不带对应的故事数据 json；默写版缺失数据 json 时提示重新生成，不静默解析带表格的 md。
- 表格逐处列出不去重，正文加粗较多时表格行数等于加粗处数，与数据 json 的清单逐项一致。

## 验证

- `tests/unit/core/test_render.py`：表格配对与转义、逐处保留、追加后不含加粗、空清单不追加。
- `tests/integration/flows/test_story_flow.py`、`tests/integration/flows/test_model_chain.py`：词汇表追加到故事末尾、重复词条全列、校验失败保留原故事、无加粗不追加表格。
- `tests/integration/flows/test_dictation_flows.py`：英文与中文默写版从故事数据 json 读取纯原文，不泄露词汇表。
- `tests/unit/infra/test_pdf.py`：`writing_` 套完整写作样式、`story_` 仅套表格样式（不含写作标题样式）。
