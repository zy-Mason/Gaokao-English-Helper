# 0013 故事词汇清单以表格附在故事末尾

- 状态：已采纳
- 日期：2026-12-24

## 背景

[0012](0012-story-vocab-checklist.md) 已让写故事后追问逐处词汇清单并落盘 `.vocab.json`，但这份清单只供程序读取，用户打开故事 md 或 PDF 看不到；复习时还需要对照另一个文件。写作表达整理已经有一套成熟的中文 / English 四列对照表格版式与 PDF 样式，故事末尾的词汇清单希望直接复用这套视觉效果。

## 选项与取舍

- **只保留独立 `.vocab.json`（拒绝）**：故事 md/PDF 仍是纯正文，用户看不到词汇清单；打印或手机查看时无法直接在故事后复习词汇。
- **把词汇清单表格附在故事 md 末尾（采纳）**：故事正文之后追加 `## 词汇清单（N 条）` 与四列表格，PDF 由 `story_` 文件名自动套表格样式；`.vocab.json` 保持原样继续作为机器可读数据源与中文默写复用来源。
- **逐处全列 vs 相同 `(en, zh)` 去重（采纳逐处全列）**：与正文加粗出现顺序、`.vocab.json` 条目一一对应，不丢失同词不同语境（如 `run` 竞选 / 经营 / 刊登）的信息；重复行略多，但清单忠实于原文。
- **表格渲染下沉到 `core.render.markdown_table`（采纳）**：格式转换是纯文本逻辑，放到 core 让 `flows.story` 与 `flows.writing_picker` 共用同一函数，避免 `story → writing_picker` 的横向依赖，也避免两处表格样式各自演化。
- **PDF 仅表格套用写作样式 vs 整篇套用（采纳仅表格）**：把表格 CSS 拆为 `infra.pdf.TABLE_STYLE_SHEET`，`WRITING_STYLE_SHEET` 保留为标题样式加表格样式；`story_` 文件只自动套 `TABLE_STYLE_SHEET`，表格外观与写作表达一致且不改变故事标题与正文排版。
- **默写版保留 vs 移除词汇表（采纳移除）**：英文 / 中文默写版如果能直接看到词汇表就等于附带答案；生成默写版前先用 `core.render.strip_story_vocab_section` 移除末尾区块，且只在末尾确实匹配生成的标题、表头、对齐行与四列数据行时才剥离，避免误删正文。

## 决定

- `core/render.py` 新增公开函数 `markdown_table`、`append_story_vocab_section`、`strip_story_vocab_section`；写作表达整理的 `build_markdown` 改为调用 `markdown_table`，输出保持不变。
- `flows/story.py` 在第二轮词汇清单校验通过并写 `.vocab.json` 后，把逐处词汇表追加到故事 md 末尾；故事没有加粗时不追加表格，校验失败时保留不含表格的原始故事 md。
- `flows/dictation.py` 的 `dictation` 与 `dictation_zh` 读取故事后先移除末尾词汇表，再生成默写版；`dictation_zh` 仍按剥离后的正文加粗序列匹配 `.vocab.json`。
- `infra/pdf.py` 拆分 `TABLE_STYLE_SHEET` 与 `WRITING_STYLE_SHEET`，`md_to_pdf` 未显式传样式时对 `writing_` 套完整写作样式、对 `story_` 仅套表格样式。

## 后果

- 故事 md 与 PDF 末尾会多出词汇表，用户可以直接在故事后复习；PDF 表格与写作表达整理外观一致，故事标题与正文排版不变。
- 旧故事 md 没有词汇表，`strip_story_vocab_section` 原样返回，默写版与旧行为一致；成功生成的新故事即使手动改过正文，只要词汇表结构完整仍能被正确移除。
- 表格逐处列出不去重，正文加粗较多时表格行数等于加粗处数；`.vocab.json` 与表格内容一致，两个产物同步变化。

## 验证

- `tests/unit/core/test_render.py`：表格配对与转义、逐处保留、追加后不含加粗、空清单不追加、剥离与对非词汇表文本的保护。
- `tests/integration/flows/test_story_flow.py` 与 `tests/integration/flows/test_model_chain.py`：词汇表追加到故事末尾、重复词条全列、校验失败保留原故事、无加粗不追加表格。
- `tests/integration/flows/test_dictation_flows.py`：英文与中文默写版移除故事词汇表，中文默写仍复用 `.vocab.json`。
- `tests/unit/infra/test_pdf.py`：`writing_` 套完整写作样式、`story_` 仅套表格样式（不含写作标题样式）。
