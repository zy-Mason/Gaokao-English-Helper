# core/ —— 领域层（无 IO）

> 导航：[src 总览](../README.md)｜[项目规范](../../docs/CONVENTIONS.md)｜[开发者手册](../../docs/DEVELOPER.md)

分层位置：**第 1 层**，只允许依赖第 0 层（`infra` / `llm`，实际只用 `infra.io` 建文件），`flows` 与入口依赖它；它不 import `flows`。

统一口径：

- 词条数据结构与 JSON 键名的**唯一定义点**在 `schema.py`，其他模块只许引用常量，不许自己写字面量 `"en"` / `"zh"` / `"score"`。
- 路径一律由调用方传入，本包不读全局工作目录状态；`store.py` 只用 `infra.io.get_file_object` 建目录与空文件。
- 不调模型、不发网络请求、不 `input()`。

## 模块一览

| 模块 | 职责（与模块 docstring 同源） | 公开接口 |
| --- | --- | --- |
| `schema.py` | 词条数据结构与 JSON 契约的唯一定义点 | `ITEMS_KEY`、`EN_KEY`、`ZH_KEY`、`SCORE_KEY`、`TAG_KEY`、`TAG_VALUES`、`WordItem`、`new_item`、`has_score`、`has_tag`、`normalize_tag`、`loads_object` |
| `store.py` | 词条库读写：每张图片对应一个同名词条文件，支持单文件读写、目录汇总与分数/标签清除 | `load_items`、`save_items`、`load_library`、`flatten_library`、`clear_scores`、`clear_tags` |
| `select.py` | 按分数抽取词条：只处理内存中的列表，无 IO、无网络 | `pick_by_score`、`select_items` |
| `render.py` | 词条渲染：给模型看的扁平文本、写作表达与故事词汇清单共用的 Markdown 表格，以及故事末尾词汇表区块的追加与剥离 | `markdown_table`、`append_story_vocab_section`、`strip_story_vocab_section`、`render` |

## 逐模块要点

### `schema.py`

- `ITEMS_KEY` / `EN_KEY` / `ZH_KEY` / `SCORE_KEY` / `TAG_KEY` 均为 `Final` 常量（让 mypy 推出 `Literal` 类型，`TypedDict.get(KEY)` 才合法）；`TAG_VALUES` 为写作分类标签的合法取值。
- `WordItem` 为 `TypedDict`，字段 `en` / `zh` / `score` / `tag`；`new_item(en, zh)` 的 `score` 与 `tag` 初始为 `None`。
- `has_score(item)` 判断分数是否合法（打分跳过与清除统计共用同一口径）；`normalize_tag(value)` 把标签规范化成去首尾空白的小写字符串，`has_tag(item)` 基于它判断标签是否为 `TAG_VALUES` 中的合法值（`writing_picker` 跳过已打标签词条与 md 分组共用同一口径，读写的归一化保持一致）。
- `loads_object(text)` 截取最外层 `{}`，兼容模型返回的代码围栏。

### `store.py`

- `load_items(path)`：空文件视为 `[]`；缺 `items`、`items` 不是对象列表、JSON 语法错统一抛 `ValueError`，保证调用方拿到的一定是 `list[dict]`。
- `save_items(items, path)`：`indent=4`、`ensure_ascii=False`，返回写出的路径。
- `load_library(directory)`：读取目录下全部词条文件，按文件名排序返回 `[(文件路径, 词条列表), ...]`；单个畸形文件记录警告后跳过，不拖累其它图片的词条；目录不存在返回 `[]`。
- `flatten_library(groups)`：把按文件分组的词条汇总成一份列表，供打分与写故事在全局范围选词。
- `clear_scores(directory)`：把目录下全部词条文件的分数置 `None` 并返回清除个数。
- `clear_tags(directory)`：把目录下全部词条文件的标签置 `None` 并返回清除个数（仅统计合法标签，供重新打标签）。

### `select.py`

- `select_items(items, word_num, pool_num=None)`：`pool_num` 为空取分数最高 N 个；指定则交给 `pick_by_score` 做分数加权不放回抽样，全 0 分退化为等概率。
- 结果统一按分数降序；不修改入参。

### `render.py`

- `render({"items": [...]})` → 每行 `英文 中文 分数`，作为写故事请求的 user 消息。
- `markdown_table(items)` 生成四列表格（`中文 | English | 中文 | English`，每行两条、左中文右对齐英文），单元格压成单行并转义 `|` 与 HTML 特殊字符；写作表达整理与故事词汇清单共用，保证版式一致。
- `append_story_vocab_section(text, items)` 在故事末尾追加 `## 词汇清单（N 条）` 与上述表格；`items` 逐处列出不去重，词汇表不使用加粗；`items` 为空时原样返回。
- `strip_story_vocab_section(text)` 供默写版移除故事末尾追加的词汇表；只有末尾确实匹配生成的标题、表头、对齐行与四列数据行时才剥离，避免误删正文。

改 `WordItem` 字段或键名时，按[开发者手册 · 数据契约](../../docs/DEVELOPER.md#3-数据契约)的同步清单逐处修改。

本包测试见 [测试指南 · 测试文件清单](../../tests/README.md#5-测试文件清单)。
