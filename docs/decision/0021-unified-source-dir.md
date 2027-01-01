# 0021 统一素材目录、文本导入与移除 full

- **状态**：已采纳
- **日期**：2027-01-01

## 背景

词条库最初只能由图片经 OCR 建立，素材固定放在工作目录下的 `images/`，交互菜单的“图片识别”与 headless 的 `ocr` 动作都只认图片，任务 JSON 还提供一个把识别、排名、写故事、默写等串起来的 `full` 动作。

实际使用中至少有三处不够用：老师手里常有成段的 txt/md 词汇材料（讲义、导学案、备课文稿），不用拍照也能建库；图片与文本分属不同目录、不同入口会让用户反复在两套概念间切换；`full` 把多个阶段绑成一个黑盒，脚本想调整阶段或跳过某步时只能绕开它。

约束是：**不能破坏旧版工作目录与旧版任务 JSON**。旧工作目录里可能只有 `images/`，旧任务 JSON 里可能写着 `image_source` 或 `full`。

## 选项与取舍

- **图片与文本各自独立目录、独立菜单与动作**：实现最直白，但素材、去重、命名冲突要维护两套；用户要在“图片识别”和“文本整理”之间做与目标无关的选择。
- **只支持结构化文本（表格/列表逐行解析）**：能精确补字段，但把大量非格式化材料挡在门外，且每种格式都要单独写解析与报错。
- **统一素材目录 + 文本按非格式化整段整理 + 单一入口（选择）**：所有素材都放进 `data/source`，一份素材对应 `data/json` 下一个同名 json，图片走 `dsocr → aijsoner`、txt/md 走 `read_text_file → split_chunks → aijsoner`，在下游看来都是 `WordItem` 列表；交互入口只剩一个“建立词条库”，headless 的 `ocr` 同时处理两类素材。代价是文本需分块、编码与失败处理要自己兜底，并要解决图片与文本同名撞车。
- **去掉 `full` 后由脚本自行编排**：交互菜单里的“一键全流程”仍保留给人工使用；headless 只保留单步动作，脚本按需组合。代价是旧任务 JSON 里的 `full` 会变成未知动作，需要文档给出等价动作序列。
- **兼容代码就地标记 + 独立清理清单（选择）**：所有旧版兼容逻辑用 `COMPAT-2.0(<id>)` 注释标出，清理步骤集中写在 [COMPAT-2.0.md](../COMPAT-2.0.md)，不改动开发者手册与验证文档；2.0 时按清单一次性删除。代价是短期内代码里留有可见的临时代码。

## 决定

- **统一素材目录**：素材目录固定为 `<workspace>/data/source`，图片与 txt/md 混放；`infra.paths` 以 `source_dir` 取代原 `images_dir`。
- **旧版自动搬迁**：`prepare_workspace` 在创建目录前调用 `infra.compat.migrate_legacy_images`，把旧 `<workspace>/images` 递归合并进 `data/source`：内容逐字节相同的文件去重丢弃；同名但内容不同的旧文件改名为 `<原文件名>_legacy<后缀>`（再冲突顺延 `_legacy_2`）；文件与目录类型冲突时旧项同样加 `_legacy` 后缀；搬迁失败的项留在原目录并告警，原目录仅在不剩内容时删除。搬迁幂等，旧目录与 `data/source` 同时存在时也执行。
- **非格式化文本导入**：txt/md 不做结构化解析。`infra.io.read_text_file` 依次尝试 UTF-8（含 BOM）/UTF-16（BOM）/GB18030 解码并统一换行；`flows.text_import` 按空行与 Markdown 标题分块（单块上限 `TEXT_CHUNK_CHARS = 3000`，超长再按换行、空格、硬切拆分），并发上限 `TEXT_CONCURRENCY = 10`，每块交给 `aijsoner` 整理，文件内按 `(en, zh)` 去重保序。单个文件是全有或全无：任一分块失败则整份不落盘，避免半截 json 被幂等规则永久跳过。
- **同目录分派与冲突命名**：`flows.source_import.import_sources` 统一扫描 `data/source`，先用 `infra.paths.assign_item_paths` 为每个素材一次性分配目标路径（同名撞车依次 `_2`、`_3`），再按后缀分派到图片或文本链路；已存在同名 json 的素材直接跳过，单文件失败不影响其余素材。
- **入口合并**：交互菜单选项 1 改为“从 data/source 建立词条库（图片 OCR + txt/md 文本整理，每份素材写入 data/json 下同名 json）”；引导流程只问一个“素材来源目录”，留空跳过复制，随后统一建立词条库。headless 的 `ocr` 动作同样处理 `data/source` 中全部素材。
- **headless 契约调整**：任务 JSON 的来源字段统一为 `source_dir`（复制图片与 txt/md 到 `data/source`），旧 `image_source` 保留兼容且与 `source_dir` 互斥（同时填写报错），只复制图片；`TASK_ACTIONS` 移除 `full`，旧 JSON 中的 `full` 作为未知动作被拒绝；显式给出 `source_dir` 或 `image_source` 时始终校验其存在且含对应素材并在执行前复制（目标已有同名文件覆盖）；未给出时，工作目录的 `data/source` 或旧 `images` 下需有至少一个受支持素材，否则含 `ocr` 任务报错。
- **兼容代码可清理**：旧版兼容点全部以 `COMPAT-2.0(<id>)` 标注（ID 为 `legacy-images-migration`、`legacy-headless-image-source`），对应动作与文件列在 [COMPAT-2.0.md](../COMPAT-2.0.md)；开发者手册与验证文档只描述当前功能契约，不列清理清单。

## 后果

- 用户只需记住一个素材目录与一个入口，图片和文本可以混放；工具不再要求文本是表格或固定格式。
- 旧工作目录与旧任务 JSON 在升级后继续可用：`images/` 在下次准备工作目录时自动并入 `data/source`，`image_source` 仍被接受；但旧任务 JSON 里的 `full` 需改为等价动作序列（`ocr → rank → writing → story → merge`）。
- 文本整理按块调用模型，长文件会产生多次调用；单个文件失败时不会留下半成品，也不会影响同批其他素材。
- 素材与 json 按“一份素材一个同名 json”一一对应，同名不同后缀不会互相覆盖，但删除素材并不自动删除旧的 json（沿用既有幂等语义）；覆盖同名素材也不会自动重建其 json。迁移保留旧 `images` 的子目录结构，而素材扫描只覆盖 `data/source` 下一层，嵌套旧素材需手动移到顶层。
- 升级到 2.0 时可按 `grep -rn "COMPAT-2.0" src tests` 找到全部兼容点一次性清理，并删除 `src/infra/compat.py` 与 `docs/COMPAT-2.0.md`。

## 验证

- `tests/unit/infra/test_compat.py`：旧 `images` 搬迁、同内容去重、冲突改名与 `_legacy_2` 顺延、子目录合并与类型冲突、重复执行幂等、失败项保留、`prepare_workspace` 触发搬迁。
- `tests/unit/infra/test_paths.py`：`source_dir`、`assign_item_paths` 冲突后缀、`data/source` 或旧 `images` 为文件时拒绝。
- `tests/unit/infra/test_io.py`：`find_texts` / `find_sources`、编码回退（UTF-8 BOM、UTF-16、GB18030、非法字节报错）、`copy_sources` 复制图片与文本、仅复制图片的兼容用法、失败原子性与目标目录合并。
- `tests/unit/flows/test_text_import.py`、`tests/unit/flows/test_text_import_private.py`：分块（空行、标题、超长硬切）、文件内去重、多块合并、分块失败报错与不落盘。
- `tests/integration/flows/test_ocr_flow.py`：`import_sources` 处理图片与 txt/md、同名素材 `_2` 命名、跳过已存在 json、单文件失败隔离、忽略不支持的后缀。
- `tests/unit/flows/test_headless.py`、`tests/integration/flows/test_headless_flow.py`：`full` 被拒绝、`source_dir` 与旧 `image_source` 的解析/互斥/始终校验与复制行为、空素材目录按无素材处理、`ocr` 统一入口、等价动作序列。
- `tests/integration/app/test_workspace_setup.py`、`tests/integration/app/test_cli_menu.py`：素材来源目录提示（留空跳过、非法重问、旧目录自动搬迁不提示）与选项 1 的统一识别。
- 清理清单见 [COMPAT-2.0.md](../COMPAT-2.0.md)，本文不重复列出。
