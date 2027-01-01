# infra/ —— 基础设施层

> 导航：[src 总览](../README.md)｜[项目规范](../../docs/CONVENTIONS.md)｜[开发者手册](../../docs/DEVELOPER.md)

分层位置：**第 0 层**（与 `llm/` 并列最底层），不 import 任何内部包；`core`、`flows` 与入口都依赖它，反向依赖会被 `tests/integration/contracts/test_verify_layers.py` 直接判失败。

## 模块清单

| 模块 | 职责 |
| --- | --- |
| `paths.py` | 工作目录状态与目录布局：`data/source`/`data`/`output` 都归到进程级唯一工作目录下，负责素材目录与词条 json 路径分配，故事数据落在 `data/stories` |
| `compat.py` | 2.0 兼容层：旧版 `<工作目录>/images` 素材目录的探测与搬迁合并，清理清单见 [COMPAT-2.0](../../docs/COMPAT-2.0.md) |
| `log.py` | 统一日志配置：终端级别控制与四文件全量落盘（`geh.log` / `model.log` / `timing.log` / `error.log` 轮转）；界面文案经 `ui_log` 输出、耗时经 `elapsed` 记录 |
| `io.py` | 文件读写与查找：图片与 txt/md 素材查找、文本编码回退读取、统一素材复制；只按给定路径操作，是否位于工作目录内由调用方按需校验 |
| `pdf.py` | md → pdf 转换，`pdfpecker` 在函数内懒加载；未显式传样式时按 `writing_` / `story_` 文件名套用对应样式 |
| `cli.py` | 命令行输入的小工具：输入归一化、正整数/是否校验与语义化询问 |
| `preflight.py` | 启动前依赖预检：检查当前入口所需第三方依赖是否已安装且可导入 |
| `config.py` | `geh_settings.json` 的查找、校验、模板生成与 API Key 有效性检查，含按绝对路径读入提示词文件；字段契约见[开发者手册 · 配置文件契约](../../docs/DEVELOPER.md#31-配置文件契约) |

公开接口与实现细节见各模块 docstring 与 `__all__`。

## 边界与不做的事

- 目录布局与路径派生只在本包出现，业务层不得拼路径字符串；内部派生路径的越界校验统一走 `ensure_in_workspace`（只做字面路径比较，不解析符号链接；未设置工作目录时直接失败）。素材来源目录、提示词与任务 JSON 属于用户提供的外部只读输入，不要求位于工作目录内。
- 除 `pdf.py` 函数内懒加载第三方库外只用标准库与同层 `infra.log` 的日志/计时工具；`preflight.py` 不 import 内部模块。
- 不反向依赖 `flows`；`preflight` 不发网络请求；`config` 只读配置、判有效性，不负责应用配置。
