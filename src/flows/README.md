# flows/ —— 业务流程层

> 导航：[src 总览](../README.md)｜[项目规范](../../docs/CONVENTIONS.md)｜[开发者手册](../../docs/DEVELOPER.md)

分层位置：**第 2 层**，可依赖 `core` / `infra` / `llm`，被 `main_cli` 与 `main_headless` 入口调用；本包不 import 入口模块；同层横向依赖必须列入 `FLOWS_WHITELIST`，规则见[项目规范 C1.3](../../docs/CONVENTIONS.md#c1-依赖规范)。

## 模块清单

| 模块 | 职责 |
| --- | --- |
| `json_retry.py` | 结构化 JSON 调用的容错：结构、条数或词条对应不合格时，把回答接回同一对话追问重发 |
| `source_import.py` | 统一素材导入编排：扫描 `data/source` 的图片与 txt/md，统一分配同名 json 路径、分派两条识别链并汇总结果 |
| `ocr.py` | 图片识别链：图片 → OCR 文字 → 词条，供统一素材导入调用 |
| `text_import.py` | txt/md 文本整理链：编码回退读取、分块、复用 `aijsoner` 整理并在文件内去重 |
| `rank.py` | 词条打分：汇总全部素材词条文件后全局随机分组，每批打 1–10 分，多轮取平均并写回各自文件 |
| `story.py` | 批量生成英语小故事：选词 → 调模型写作并生成词汇清单 → 落盘 md 与 `data/stories` 数据 json → 转 PDF |
| `dictation.py` | 默写版生成：从故事数据 json 读取纯故事原文，逐篇或对 `output/md` 下全部故事把加粗短语挖成横线（英文版），或换成中文并补横线（中文版） |
| `writing_picker.py` | 写作表达整理：按页给未打标签的词条打标签并落盘，再按标签生成两列对照 md 与 PDF |
| `headless.py` | Headless 任务编排：任务 JSON 解析与结构校验纯函数、路径与文件系统前提校验、顺序执行与结果摘要（`ocr` 复用统一素材导入） |

公开接口与实现细节见各模块 docstring 与 `__all__`；并发参数表见[开发者手册 · 并发与容错参数](../../docs/DEVELOPER.md#5-并发与容错参数)。

## 边界与不做的事

- 不解析菜单输入、不做交互确认（那在 `infra/cli.py` 与入口里）。
- 不直接 `open()`：文件读写只走 `infra.io` / `infra.paths`，路径全部从 `infra.paths` 派生。
- 不自行重试传输故障：传输类交给 `llm/client.py` 的 `max_retries=2`，内容不合格交给 `ask_json_with_retry`，两者不叠加。
