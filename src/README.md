# src/ —— 包根与入口

> 导航：[项目文档](../docs/README.md)｜[项目规范](../docs/CONVENTIONS.md)｜[开发者手册](../docs/DEVELOPER.md)

`src` 是**唯一的包根**：所有内部导入都以它为准，入口一律用模块方式启动。整个仓库只有这一层放代码，入口文件（`main_cli.py`、`main_headless.py`）与四个业务包平级。

```powershell
python -m src.main_cli      # 交互式命令行入口
python -m src.main_headless <任务 JSON 绝对路径>   # 无人值守执行
python -m src.dev.ai        # 手动调试脚本
```

把入口当脚本直接跑（`python src/main_cli.py`）时 `__package__` 为空，入口会直接 `SystemExit` 提示改用模块方式。

## 目录地图

| 位置 | 一句话职责 | 细节 |
| --- | --- | --- |
| `src/__init__.py` | 包根标记，本模块不导出名称 | [本文 · 包根约定](#包根约定) |
| `main_cli.py` | 交互式命令行入口：菜单交互，把输入校验后交给 flows 层的流程，单流程出错只提示不退出 | [模块 docstring](main_cli.py) |
| `main_headless.py` | headless 入口：读取任务 JSON 顺序执行，stdout 输出 JSON 摘要，失败返回非零退出码 | [模块 docstring](main_headless.py) |
| `infra/` | 第 0 层：工作目录与 `data/source` 素材目录、旧版素材目录兼容搬迁、文件读写、PDF、命令行输入、配置与统一日志 | [infra/README.md](infra/README.md) |
| `llm/` | 第 0 层：模型客户端与提示词文本，零内部依赖 | [llm/README.md](llm/README.md) |
| `core/` | 第 1 层：数据契约、词条库、选词、渲染 | [core/README.md](core/README.md) |
| `flows/` | 第 2 层：统一素材导入（图片 OCR + txt/md 文本整理）→ 打分 → 故事 → 默写版 → 写作表达整理的编排与 JSON 容错 | [flows/README.md](flows/README.md) |
| `dev/` | 手动调试脚本：真实调用模型看输出，不进离线测试 | [dev/README.md](dev/README.md) |

分层与依赖方向见[开发者手册 · 架构总览](../docs/DEVELOPER.md#1-架构总览)，硬约束与判定方式见[项目规范 · C1](../docs/CONVENTIONS.md#c1-依赖规范)。

## 包根约定

- **入口两段式检查**：`main_cli.py` 只在作为 `__main__` 运行时、且在任何会导入第三方依赖的业务 import 之前调用 `infra.preflight.run_dependency_check()`，只检查第三方依赖（依赖缺失时也能给出可读提示）；被测试导入时不触发。`main_headless.py` 同样先查第三方依赖，通过后才延迟导入 `flows.headless`（保证缺依赖时 stdout 仍只输出 JSON 摘要）。Key 与配置依赖工作目录，在选定工作目录后由 `infra.config.check_workspace_config` 完成，通过后入口调用 `llm.client.configure`、`llm.prompts.configure_prompts` 与 `llm.prompts.configure_story_names` 应用生效配置。
- **相对导入与 `__all__`**：硬约束与判定方式见 [项目规范 C1.4](../docs/CONVENTIONS.md#c1-依赖规范) 与 [C1.5–C1.8](../docs/CONVENTIONS.md#c1-依赖规范)。
