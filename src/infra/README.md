# infra/ —— 基础设施层

> 导航：[src 总览](../README.md)｜[项目规范](../../docs/CONVENTIONS.md)｜[开发者手册](../../docs/DEVELOPER.md)

分层位置：**第 0 层**（与 `llm/` 并列最底层），不 import 任何内部包；`core`、`flows` 与两个入口都依赖它，反向依赖会被 `tests/integration/test_layers.py` 直接判失败。

本包统一口径：

- 目录布局与路径派生只在这里出现，业务层不得拼路径字符串。
- 所有手输路径先过沙箱校验（`ensure_in_workspace`），越界抛 `ValueError`。
- 除 `pdf.py` 在函数内懒加载第三方库外，本包只用标准库；`config.py`、`preflight.py` 完全不 import 内部模块。

## 模块一览

| 模块 | 职责（与模块 docstring 同源） | 公开接口 |
| --- | --- | --- |
| `paths.py` | 工作目录状态与目录布局：整个进程共用一个工作目录，`images`/`data`/`output` 都归到它下面，md 与 pdf 分置 `output` 子目录 | `workspace_dir`、`images_dir`、`data_dir`、`json_dir`、`item_json_path`、`output_dir`、`md_dir`、`pdf_dir`、`validate_workspace`、`set_workspace`、`prepare_workspace`、`is_in_workspace`、`ensure_in_workspace` |
| `io.py` | 文件读写与查找：只按给定路径操作，是否位于工作目录内由调用方按需校验 | `get_file_object`、`find_images`、`copy_images`、`find_json_files`、`find_latest_md`、`unique_path` |
| `pdf.py` | md → pdf 转换：md 统一来自 `output/md`、pdf 统一写到 `output/pdf`；`pdfpecker` 在函数内导入，不做 PDF 的流程不必拖入这个重量级依赖 | `md_dir_to_pdf`、`md_to_pdf` |
| `cli.py` | 命令行输入的小工具：统一输入归一化和正整数校验，供菜单和完整流程共用 | `normalize_digits`、`ask_positive_int`、`ask_yes_no`、`ask_word_num`、`ask_story_count` |
| `preflight.py` | 启动前依赖预检：检查当前入口所需的第三方依赖是否已安装且可导入 | `ENTRY_DEPENDENCIES`、`ENTRY_LABELS`、`check_dependencies`、`run_dependency_check` |
| `config.py` | 配置文件（`geh_settings.json`）的查找、校验、模板生成与 API Key 有效性检查 | `CONFIG_FILENAME`、`API_KEY_ENV`、`DEFAULT_BASE_URL`、`DEFAULT_MODEL`、`API_KEY_TIMEOUT`、`PROMPT_KEYS`、`TOP_LEVEL_KEYS`、`ConfigError`、`Settings`、`KeyCheckResult`、`ConfigCheckResult`、`discover_config`、`load_config`、`resolve_settings`、`build_template`、`create_template`、`check_api_key`、`check_workspace_config`、`guide_text` |

## 逐模块要点

### `paths.py`

- 模块级 `_WORKSPACE` 保存当前工作目录，**全进程唯一**；它是私有名称，跨模块只能通过下面的公开函数读写。
- `validate_workspace(path)` 只校验目录存在、且已有 `images` 时必须是文件夹（缺失允许；被同名文件占位抛 `NotADirectoryError`），返回绝对路径，**不改全局状态**——Web 端校验候选目录时先调它，全部通过才 `prepare_workspace`。
- `set_workspace(path)` 在 `validate_workspace` 之上写 `_WORKSPACE`；`prepare_workspace(path)` 创建 `images/`、`data/`、`output/md/`、`output/pdf/`。
- `item_json_path(image_path, out_dir=None)` 把图片映射到同名词条文件（`images/unit1.jpg` → `data/json/unit1.json`），对应关系只由文件名决定；`out_dir` 为空时取当前工作目录的 `data/json`。
- `json_dir()`、`item_json_path()`、`md_dir()`、`pdf_dir()` 等派生路径必须在 `set_workspace` / `prepare_workspace` 之后调用，**不能存成模块常量**。
- `is_in_workspace(path)` 用 `normcase` 前缀比较（Windows 大小写不敏感）；`ensure_in_workspace(path, what)` 越界抛 `ValueError`。

### `io.py`

- `get_file_object(file_path, ...)` 自动建目录与空文件，默认追加模式。
- `find_images(path)` 只看一层，按后缀白名单过滤。
- `copy_images(source_dir, dest_dir)` 把来源目录下一层的图片复制进目标目录（不递归、保留文件名与修改时间、目标目录自动创建、同名覆盖），返回目标路径列表。先复制到同级临时目录，全部成功后才整体移入目标目录（目标不存在时一次改名，已存在时逐文件覆盖）：中途失败不会留下半截图片或空的 `images/`，临时目录也会清理。来源目录不是目录时抛 `NotADirectoryError`，复制失败抛 `OSError`。
- `find_json_files(path)` 列出目录下一层全部 `.json` 并按文件名排序；目录不存在时返回空列表（首次识别前 `data/json` 还没建）。
- `find_latest_md(exclude_dictation=True)` 只扫描 `output/md`，默认排除文件名含 `_dictation` 的产物，按 `(mtime, path)` 取最大，保证结果稳定；工作目录未设置或目录不存在时返回 `None`。
- `unique_path(path)` 冲突时追加 `_2`、`_3`。

### `pdf.py`

- `md_to_pdf(md_path)` 先做沙箱校验，再 `import pdfpecker`（**函数内懒加载**，导入业务模块时不触发）。
- 用字体栈 `cjk_style_sheet` 让正文与 code/pre 都能命中中文字体。
- 输出固定写到 `output/pdf` 下与源文件同名的 PDF，目录不存在时自动创建。
- `md_dir_to_pdf()` 扫描 `output/md` 下所有 md 逐个转换，目标 PDF 已存在的跳过；返回 `(新生成的 pdf 路径列表, 跳过的 pdf 路径列表)`，md 目录不存在时返回两个空列表。

### `cli.py`

- `normalize_digits`（NFKC + strip）、`ask_positive_int` 循环校验、`ask_yes_no`（只认 y / yes / 是，回车算否）。
- `ask_word_num` / `ask_story_count(limit)` 是语义化封装；篇数超过 `limit` 时用 `ask_yes_no` 二次确认，拒绝则重新输入。
- `limit` 由调用方传入（`main_cli.py` 传 `STORY_CONCURRENCY`），本包不反向依赖 `flows`。

### `preflight.py`

- 仅用标准库、不 import 内部模块，因此依赖缺失时也能给出可读提示。
- `check_dependencies(modules)` 实际逐个 `import`，能发现缺失的传递依赖。
- `run_dependency_check(entry)` 按入口依赖集检查（CLI：`openai`、`pdfpecker`；Web 另加 `nicegui`），失败打印原因并 `SystemExit(1)`，**不做任何网络请求**。

### `config.py`

- `CONFIG_FILENAME = "geh_settings.json"`；`discover_config` 从工作目录逐级向上找，找到第一个文件即停止。
- `load_config` 拒绝未知顶层字段、未知 `prompts` 键与类型错误，并报告语法错误行列。
- `resolve_settings` 合并空值与环境变量：`api_key` 空串回退 `DEEPSEEK_API_KEY`，`base_url` / `model` 空串用内置值，`prompts` 五个键各自独立、空白串不覆盖。
- `build_template` 生成字段顺序固定的模板字典；`create_template` 在指定工作目录根写模板（不写 `version`），已存在拒绝覆盖，上层已有配置时仍写入并返回上层路径。
- `check_api_key` 用 `urllib` 请求 `<base_url>models`，区分 `ok` / `missing` / `invalid` / `insufficient` / `http_error` / `network`（401/403 判无效、402 判余额不足、非 200 判服务异常、连接或超时判网络不可用）。
- `check_workspace_config` 在扫描不到配置且结果为 `missing` 或 `invalid` 时自动在工作目录根创建模板，已有配置或其他失败类型不创建。
- `guide_text` 生成统一的中文引导文案。

## 边界与不做的事

- 不反向依赖 `flows`：需要 flows 侧参数时由入口传进来，不 import。
- `preflight` 不发网络请求；Key 是否有效由 `config.check_api_key` 判定，且只由入口在选定工作目录后调用。
- `config` 只负责“读配置、判有效性”，**不负责应用配置**——应用到 `llm.client.configure` 与 `llm.prompts.configure_prompts` 的动作在入口里做。

## 相关测试

| 测试文件 | 覆盖内容 |
| --- | --- |
| `tests/unit/test_paths.py` | 工作目录沙箱、`validate_workspace`（含 `images` 被文件占位报错）/ `prepare_workspace`、`md_dir` / `pdf_dir` 布局、越界报错、`unique_path` |
| `tests/unit/test_io.py` | `get_file_object` 自动建目录与追加写、`find_images` 后缀过滤、`copy_images` 只复制图片并自动建目标目录、复制中途失败不留半截目录、目标已存在时合并覆盖、`find_json_files`、`find_latest_md` 边界（只扫 `output/md`） |
| `tests/unit/test_pdf.py` | `md_to_pdf` 输出到 `output/pdf`、`md_dir_to_pdf` 批量转换与跳过已存在 PDF |
| `tests/unit/test_config.py` | 模板字段与拒绝覆盖、配置解析与未知字段报错、空值合并、Key 判定（假 `urlopen` 覆盖 HTTP/网络分支）、引导文案 |
| `tests/unit/test_cli.py` | 输入归一化与篇数二次确认 |
| `tests/unit/test_preflight.py` | 依赖预检与失败退出 |
