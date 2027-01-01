# 0020 工作目录边界与外部输入

- **状态**：已采纳
- **日期**：2027-01-01

## 背景

早期把工作目录当作“路径沙箱”，要求手输路径都经 `ensure_in_workspace` 校验，并在 headless 中要求任务 JSON 自身位于 `workspace` 内。实际使用中，图片来源目录、提示词文件和任务 JSON 都是用户显式提供的只读输入，天然可能放在工作目录之外；任务 JSON 的 `workspace` 本身就由 JSON 声明，把任务 JSON 限制在 workspace 内不能阻止越权，只会给脚本与定时任务添麻烦。同时 `is_in_workspace` 在未设置工作目录时返回 True，形成 fail-open。

## 选项与取舍

- **继续把工作目录当安全沙箱，全面限制输入**：需要审计所有输入路径、维护大量例外；对本地单用户工具收益低，且任务 JSON 的边界自证问题仍无法解决。
- **取消全部路径校验**：实现最简单；但内部产物路径缺少统一约束，误用 `md_to_pdf` 或未设置工作目录时容易读错文件或静默放行。
- **工作目录只约束内部状态与产物，外部只读输入不受限（选择）**：`ensure_in_workspace` 只对工作目录内派生的文件路径做字面校验，未设置工作目录时直接报错；图片来源、任务 JSON、提示词文件按各自输入格式校验后允许位于任意绝对路径。代价是文档不能再宣称安全隔离，需明确本地单用户信任前提。

## 决定

- 素材来源目录（交互入口与 headless `source_dir`，以及旧版兼容的 `image_source`）、headless 任务 JSON、`geh_settings.json` 中 `prompts` 指向的 `.md` / `.txt` 提示词文件都允许位于工作目录之外：任务 JSON 仍要求绝对路径且文件存在；`source_dir` 要求存在且含图片或 txt/md，复制进 `workspace/data/source` 后再统一识别（旧版 `image_source` 只要求含图片且只复制图片）；提示词文件要求绝对路径、后缀合法、存在、UTF-8 可读且非空；配置文件仍从工作目录向上查找。
- 工作目录只约束内部状态与产物：`data/source`、`data`、`output`、日志等派生路径仍由 `infra.paths` 提供；`md_to_pdf` 调用 `ensure_in_workspace` 做最后的字面边界检查。
- 路径包含判断按绝对路径字面比较（`abspath` + `normcase` + `commonpath`），**不解析符号链接**；工作目录未设置时 `ensure_in_workspace` 抛 `ValueError`，不再 fail-open。
- 移除 `is_in_workspace` 与公开导出的 `is_within`，只保留 `ensure_in_workspace` 一个公开校验入口（内部实现函数 `_is_within` 私有）。

## 后果

- 脚本可以把任务 JSON 放在任意脚本目录，任务 JSON 的 `workspace` 仍决定实际工作目录；`source_dir`、旧版兼容的 `image_source` 与提示词文件也可自由放置。
- 不再提供安全隔离保证：符号链接按字面路径判定，工作目录本身仍由用户或任务 JSON 指定；若未来需要运行不可信任务，应另设外部允许根目录或操作系统级隔离。
- 删除 `is_in_workspace` / `is_within` 公开接口后，调用方统一改用 `ensure_in_workspace`；未设置工作目录时的行为从放行改为明确失败。
- 既有 headless 退出码映射不变：任务 JSON 位于工作目录外不再触发退出码 2，其他无效 JSON 仍为 2。

## 验证

- `tests/unit/flows/test_headless.py`：任务 JSON 位于工作目录外仍通过校验（含 `source_dir` 与旧版 `image_source` 也在工作目录外），相对路径、空路径、缺失文件与缺失 workspace 仍拒绝。
- `tests/integration/app/test_headless_entry.py`、`tests/integration/app/test_cli_menu.py`：headless 入口与菜单选项 13 接受工作目录外任务 JSON。
- 素材目录统一到 `data/source` 与来源字段 `source_dir` 的调整见[决策 0021](0021-unified-source-dir.md)。
- `tests/unit/infra/test_paths.py`、`tests/unit/infra/test_paths_private.py`：兄弟前缀、`..` 越界、空根目录与未设置 workspace 时 `ensure_in_workspace` 抛错；不校验符号链接。
- `tests/unit/infra/test_config.py`：提示词文件位于工作目录外可正常读入。
