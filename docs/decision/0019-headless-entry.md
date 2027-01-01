# 0019 Headless 入口与任务 JSON

- **状态**：已采纳
- **日期**：2026-12-27

## 背景

交互式菜单适合手工操作，但定时运行、脚本编排或无人值守场景需要不依赖终端交互的入口；同时同一份任务描述最好也能在菜单里先预览再执行，便于确认参数与工作目录后再动手。

## 选项与取舍

- **只靠菜单加选项**：仍需人工输入路径与参数，无法被脚本或定时任务直接调用。
- **单独写一个脚本直接调 flows**：入口逻辑分散，参数校验、路径校验与错误提示会在两处重复维护，测试也只能覆盖脚本内部。
- **新增 headless 入口 + 共享任务 JSON 契约（选择）**：`src/main_headless.py` 只接受任务 JSON 绝对路径，无任何交互；解析与校验的纯函数放 `flows/headless.py`，两个入口共用同一套解析、校验、执行与摘要；交互入口加选项 13，先输出解析结果、输入 `y` 才执行。代价是多一个入口与一个 flows 模块，文档与依赖检查需要同步。

## 决定

- 新增入口 `src/main_headless.py`，启动参数只能是任务 JSON 的绝对路径；依赖检查早于业务模块导入，stdout 只输出单行 JSON 摘要，界面文案与日志改走 stderr；退出码 0 成功、1 依赖 / 工作目录 / 配置失败、2 任务 JSON 无效、3 任务执行失败。
- 任务 JSON 顶层固定 `workspace`（必填）、`source_dir`（可选，统一素材来源目录）、`tasks`（必填非空）；旧版 `image_source`（仅图片）作为 2.0 前的兼容字段保留，与 `source_dir` 互斥。任务 JSON 可使用绝对路径放在任意位置，不要求位于 `workspace` 内；`source_dir` 与旧版 `image_source` 同样不受工作目录限制（见[决策 0020](0020-workspace-boundary.md)）；工作目录已有 `data/source` 或旧版 `images` 时无需提供来源，否则需要可用的来源目录。
- 动作首版取最小集合，现为 `ocr`、`rank`、`writing`、`story`、`dictation_en`、`dictation_zh`、`pdf`、`merge`、`clear_scores`、`clear_tags`，与菜单 1–11 对应；`ocr` 处理 `data/source` 全部图片与 txt/md。`full` 动作已按[决策 0021](0021-unified-source-dir.md)移除（交互菜单 7 保留），等价写法是按顺序执行 `ocr`、`rank`、`writing`、`story`、`merge`。只有 `story` 带 `pool_num`、`word_num` 与可选 `count`、`pdf`，其余动作不接受额外字段；未知字段、类型错误、越界参数都在解析阶段报错。
- `flows.headless.build_plan` 是纯函数做结构解析与校验；`validate_task_file` 校验路径与文件系统前提（任务 JSON 不要求在 `workspace` 内）；`execute_plan` 准备目录与模型配置后按序执行任务，任一步失败立即停止并返回执行摘要。
- 交互入口选项 13：读取任务 JSON 输出解析结果，输入 `y` 后执行；解析或执行失败只打印错误并回到菜单。执行时工作目录切换为任务 JSON 的 `workspace`。

## 后果

- 脚本或定时任务可通过 stdout 的 JSON 摘要与退出码判断结果，无需解析中文日志；日志仍全量写入工作目录的 `data/logs`。
- 菜单 13 执行任务会改变进程内全局工作目录，后续菜单操作作用于新目录（界面会提示当前工作目录）。
- 新增菜单流程若要暴露给 headless，需同步 `flows/headless.py` 的动作表与分发；`flows.headless` 编排各流程要登记在 `FLOWS_WHITELIST`。
- 仓库入口表述由单入口改为双入口，`AGENTS.md`、`docs/DEVELOPER.md`、`docs/CONVENTIONS.md`、`docs/README.md`、`src/README.md`、`tests/VERIFY.md` 同步更新。

## 验证

- `tests/unit/flows/test_headless.py`：动作解析与缺省参数、未知字段 / 非法类型 / 越界拒绝（含拒绝已移除的 `full`）、解析结果格式、摘要结构、任务 JSON 读取错误、路径与素材来源校验。
- `tests/integration/flows/test_headless_flow.py`：动作执行顺序、失败即停、配置失败阶段、素材来源复制到 `data/source`。
- `tests/integration/app/test_headless_entry.py`：参数与依赖失败、非法 JSON 退出码 2、工作目录外任务 JSON 可执行、成功与失败退出码映射、stdout 仅 JSON 摘要。
- `tests/integration/app/test_cli_menu.py`：选项 13 的解析展示、取消、确认执行、工作目录外任务 JSON 与无效 JSON 回菜单。
- `tests/integration/app/test_entry_smoke.py`：子进程启动 headless 入口的冒烟。
