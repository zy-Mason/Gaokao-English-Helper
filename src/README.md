# src/ —— 包根与两个入口

> 导航：[项目文档](../docs/README.md)｜[项目规范](../docs/CONVENTIONS.md)｜[开发者手册](../docs/DEVELOPER.md)

`src` 是**唯一的包根**：所有内部导入都以它为准，入口一律用模块方式启动。整个仓库只有这一层放代码，两个入口文件（`main_cli.py` / `main_web.py`）与四个业务包平级。

```powershell
python -m src.main_cli      # 命令行入口
python -m src.main_web      # 网页入口，浏览器自动打开 http://127.0.0.1:8080
python -m src.dev.ai        # 手动调试脚本
```

把入口当脚本直接跑（`python src/main_cli.py`）时 `__package__` 为空，入口会直接 `SystemExit` 提示改用模块方式。

## 目录地图

| 位置 | 一句话职责 | 细节 |
| --- | --- | --- |
| `src/__init__.py` | 包根标记，本模块不导出名称 | 本文 · §3 包根约定 |
| `main_cli.py` | 命令行入口：菜单交互，把输入校验后交给 flows 层的流程，单流程出错只提示不退出 | 本文 · §1 |
| `main_web.py` | Web 入口：用 NiceGUI 把 flows 层的流程包装成网页界面，与 `main_cli.py` 共用同一套业务代码 | 本文 · §2 |
| `infra/` | 第 0 层：工作目录、文件读写、PDF、命令行输入、配置与启动预检 | [infra/README.md](infra/README.md) |
| `llm/` | 第 0 层：模型客户端与提示词文本，零内部依赖 | [llm/README.md](llm/README.md) |
| `core/` | 第 1 层：数据契约、词条库、选词、渲染 | [core/README.md](core/README.md) |
| `flows/` | 第 2 层：OCR → 打分 → 故事 → 默写版 → 写作表达整理的编排与 JSON 容错 | [flows/README.md](flows/README.md) |
| `dev/` | 手动调试脚本：真实调用模型看输出，不进离线测试 | [dev/README.md](dev/README.md) |

分层与依赖方向见[开发者手册 · 架构总览](../docs/DEVELOPER.md#1-架构总览)，硬约束与判定方式见[项目规范 · C1](../docs/CONVENTIONS.md#c1-单向依赖不得反向)。

## 1. `main_cli.py`（命令行入口）

模块 docstring：命令行入口：菜单交互，把输入校验后交给 flows 层的流程，单流程出错只提示不退出。

| 名称 | 职责 |
| --- | --- |
| `MENU` / `CHOICES` | 菜单文案与合法编号（按词条库 / 写故事 / 默写与 PDF / 配置分区；含选项 4 整理写作表达、选项 5 清除标签、选项 12 合并全部 md 并转 PDF、选项 13 生成配置模板），**两处必须同步**；新增选项两处都要改 |
| `read_choice` | NFKC 归一化输入（全角 `９` → `9`） |
| `ask_md_path` | 询问 md 路径，回车则用 `find_latest_md()` 的默认值，并做工作目录沙箱校验 |
| `create_config_template` | 选项 13：调用 `infra.config.create_template(workspace_dir())`，提示模板路径；上层已有配置时提示“新模板优先生效”；已存在时提示拒绝原因 |
| `run_full_pipeline` | 完整流程：识别无产出则提前结束 → 打分 → 询问取词数与故事数 → 生成并转 PDF |
| `run_choice` | 单个选项的分发；每个分支只做“取输入 + 调用一个 flow 入口” |
| `ask_workspace` | 校验并设置工作目录，创建 `images/`、`data/`、`output/md/`、`output/pdf/`；工作目录没有 `images/` 时由私有 `_ask_image_source` 询问图片来源目录，先把图片复制进 `images`、成功后再切换工作目录；复制失败提示并重问来源目录，不会留下半截图片或空的 `images/` |
| `interact` | 先确认工作目录 → `check_workspace_config` 校验配置与 Key → 失败提示原因与 `guide_text` 并 `SystemExit(1)`；通过后由私有 `_apply_settings` 应用到 llm 客户端与提示词，之后每个流程执行完都回到菜单，单流程异常只提示并继续 |
| `_apply_settings`（私有） | 把 `Settings` 拆给 `llm.client.configure` 与 `llm.prompts.configure_prompts`；私有名称，别的外部模块不得导入 |

`__main__` 中只有一个 `asyncio.run(interact())`：整个进程共用一个事件循环，`AsyncOpenAI` 客户端的连接池才能跨流程复用。

## 2. `main_web.py`（网页入口）

和 `main_cli.py` 共用同一套 flows，不重复实现业务；公开接口为 `LOG_MAX_LINES`、`WebUI`、`index`。

| 位置 | 职责 |
| --- | --- |
| `_WebLogHandler`（私有） | 挂到项目根 logger 的 logging handler：固定 DEBUG 级别，把 `src.ui` 的界面文案只显示正文（带异常时附堆栈），其余诊断日志用统一格式（时间、级别、logger 名与任务标识），写入网页环形缓冲；界面文案与诊断日志都只有日志一个来源，不再从 `stdout` 截流或做去重 |
| `_attach_web_log_handler`（私有） | 把 `_WebLogHandler` 挂到 `src` logger，重复调用不叠加；入口启动时调用 |
| `WebUI._build` | 页面骨架：工作目录 → 词条库（含整理写作表达） → 写故事 → 默写版与 PDF → 运行日志 |
| `WebUI.start_flow` / `_execute` | `asyncio.create_task` 跑流程：点击立即返回、页面不卡；进程内 `_RUNNING` 保证同时只跑一个流程，异常只记日志不中断服务 |
| `WebUI._notify` | 包一层 `ui.notify`，页面已关闭（无 slot 上下文）时抛的 `RuntimeError` 直接吞掉，避免未捕获异常刷服务端日志 |
| `WebUI.refresh_status` | 刷新工作目录、词条统计与最新故事；它跑在页面构建路径上，所以读词条库时只用 `load_library`（单个畸形文件已降级为记录警告并跳过），不抛异常（否则整页 500 打不开） |
| `WebUI._flush_log` | `ui.timer(0.5)` 按序号把新日志推给页面，多个标签页各自维护进度；同时把进程级 `_RUNNING` 同步到本页状态，别的标签页发起流程时本页也能看到“正在运行” |
| `WebUI.on_set_workspace` / `_validate_candidate` | 校验异步执行（`asyncio.to_thread`）：先 `validate_workspace` 校验目录（已有 `images` 必须是文件夹），目录没有 `images/` 时校验「图片来源目录」输入（必须存在且含图片），再 `check_workspace_config` 查找配置并联网校验 Key；全部通过且 `_RUNNING` 为空时，先在后台线程把来源图片复制进候选目录的 `images`（复制失败只提示，不切换工作目录、不留下半截目录），再 `prepare_workspace` 设置全局工作目录并应用配置。`_validating` 与设置/模板按钮的禁用状态保持到复制结束；等待网络与复制后各检查一次 `_RUNNING`，防止期间有流程启动 |
| `WebUI._show_config_error` | 校验失败弹出 `ui.dialog`：显示错误原因与 `guide_text`，按钮为“取消”和异步“重新校验”；重新校验使用同一候选目录重新读取磁盘配置并联网校验，失败则刷新弹窗内容，通过后按成功分支应用工作目录 |
| `WebUI.on_create_template` | 当前工作目录按钮：写入 `geh_settings.json` 模板；已存在时通知拒绝原因；上层已有配置时仍生成并提示新模板优先生效 |
| `WebUI._confirm_story_count` | 篇数不超过 `STORY_CONCURRENCY` 直接执行；超过时弹 `ui.dialog` 确认，点“确定”才真正 `start_flow` |
| `WebUI.on_merge_pdf` | 「合并全部 md 并转 PDF」按钮：在线程里调用 `infra.pdf.md_dir_to_single_pdf`，把 `output/md` 下全部 md 合并成一份新 md 并转 PDF，没有可合并文件时提示 |
| 按钮回调 | 只做“读输入 + `_positive_int` / `_resolve_md` 校验 + 调用 flow 入口”，与 `run_choice` 的分工一致；`_resolve_md` 依次校验沙箱、`.md` 扩展名与文件存在 |

`ui.run` 固定 `reload=False`：入口里持有全局日志、工作目录与 `AsyncOpenAI` 单例，热重载会把它们放进子进程而失效。工作目录仍是进程级状态，Web 服务同时只服务一个工作目录。

运行中（`_RUNNING` 非空）`on_set_workspace` 直接拒绝切换；空闲时切换只刷新当前页，其它已打开标签页的路径显示要等它下一次刷新（流程结束或重开页面）才更新。校验失败不会切换工作目录，弹窗中修改配置文件后点“重新校验”即可原地重试。

关掉浏览器标签页不会中断正在跑的流程：`_execute` 的收尾先复位 `_RUNNING` 与日志，UI 更新失败被吞掉，下一个流程照样能启动。

## 3. 包根约定

- **入口两段式检查**：`main_cli.py` / `main_web.py` 只在作为 `__main__` 运行时、且在任何会导入第三方依赖的业务 import 之前调用 `infra.preflight.run_dependency_check("cli" | "web")`，只检查第三方依赖（依赖缺失时也能给出可读提示）；被测试导入时不触发。Key 与配置依赖工作目录，在选定工作目录后由 `infra.config.check_workspace_config` 完成，通过后入口调用 `llm.client.configure` 与 `llm.prompts.configure_prompts` 应用生效配置。
- **导入一律用相对导入**：同层用 `.schema`、跨包用 `..core.schema`（入口在包根，用 `.core.store`）；不写 `sys.path` 补丁，也不用 `core.*` 这类顶层绝对名，避免依赖启动目录或与第三方包重名。详见[项目规范 · C1](../docs/CONVENTIONS.md#c1-单向依赖不得反向)。
- **公开接口用 `__all__` 声明**：每个模块（含入口与 `dev` 脚本）都要定义 `__all__`，列全自身公开的函数、类与常量；下划线名称只在模块内部使用。详见[项目规范 · C2](../docs/CONVENTIONS.md#c2-公开接口与下划线私有)。

## 4. 相关测试

| 测试文件 | 覆盖内容 |
| --- | --- |
| `tests/unit/infra/test_cli.py` | 菜单输入归一化、篇数二次确认 |
| `tests/integration/contracts/test_verify_menu.py` | `MENU` / `CHOICES` / `run_choice` 三处同步 |
| `tests/integration/contracts/test_verify_import_chain.py` | 四个业务包与两个入口都能导入；导入后 `pdfpecker` 未被加载 |
| `tests/integration/app/test_workspace_config.py` | 工作目录配置校验链路（建模板、拒绝覆盖、失败提示） |
| `tests/unit/flows/test_writing_picker.py` / `test_writing_picker_private.py` / `tests/integration/flows/test_writing_picker_flow.py` | 写作表达整理：标签解析与落盘、每页一次请求、两列 md 与 PDF 生成 |
