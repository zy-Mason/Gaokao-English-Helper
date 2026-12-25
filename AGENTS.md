# AGENTS.md

本文件是 agent 在本仓库工作的常驻入口：只放每次会话都要知道的事，细节链接到唯一归属文档，不在这里复述。

## 项目

高考英语单词助手（Gaokao-English-Helper）：把词汇书照片 OCR 成词条 → 打分 → 让模型写故事 → 生成默写版与写作整理 → 输出 Markdown / PDF。Python 3.11，命令行（`src/main_cli.py`）与 NiceGUI 网页（`src/main_web.py`）共用同一套 `flows` 业务代码。

## 必读顺序与事实归属

同一份事实只放一处，完整分工见 [CONVENTIONS · C3 文档分工](docs/CONVENTIONS.md#c3-文档与代码对齐)。按要做什么或查什么找对应文档；改代码时按项目规范 → 开发者手册 → 所属包 README 的顺序读：

| 要做什么 / 查什么 | 看哪里 |
| --- | --- |
| 改代码、接口、分层（硬约束与判定方式） | [docs/CONVENTIONS.md](docs/CONVENTIONS.md) |
| 架构、数据契约、扩展指南 | [docs/DEVELOPER.md](docs/DEVELOPER.md) |
| 包与模块细节、公开接口 | [src 总览](src/README.md)、各包 README 与模块 docstring |
| 测试分层、夹具、逐文件清单 | [tests/README.md](tests/README.md) |
| 查门禁、加门禁 | [tests/VERIFY.md](tests/VERIFY.md) 与 [docs/VERIFY.md](docs/VERIFY.md) |
| 查某个设计为什么这样定 | [docs/decision/README.md](docs/decision/README.md) |
| 用户操作、菜单、产物、常见问题 | [docs/USER.md](docs/USER.md) |
| 文档导航 | [docs/README.md](docs/README.md) |

## 常用命令

```powershell
pytest                                   # 默认离线测试（unit + integration，含 verify 门禁）
pytest -m unit                           # 只跑单元测试
pytest -m integration                    # 只跑集成测试
pytest --cov                             # 覆盖率门禁（需安装 pytest-cov）
python -m mypy                           # 类型检查，必须 0 报错
pytest tests/live                        # 在线测试，需真实 API Key，人工按需运行
```

完整命令与测试细则见 [tests/README.md](tests/README.md)；逐条门禁见 [tests/VERIFY.md](tests/VERIFY.md)。

## 硬约束速查

- **依赖单向**：`infra(0)` / `llm(0)` → `core(1)` → `flows(2)` → `main_cli` / `main_web`(3)；`flows` 横向依赖必须登记在 `FLOWS_WHITELIST` 并写明理由。
- **公开接口**：每个模块用字面量声明 `__all__`；下划线开头为模块私有；跨模块只能导入目标 `__all__` 中的公开名称。
- **文档对齐**：每个包有 README；每个模块有中文职责 docstring 并被所属包 README 提到；文档里的路径、模块名、公开名称必须真实存在。
- **测试分层**：`tests/unit` / `tests/integration` / `tests/live` 与 marker 必须一致；公开测试不碰 `src` 私有成员，白盒测试放 `*_private.py`。
- **登记同步**：新增/改名/删除测试文件同步 [tests/README.md](tests/README.md)；新增文档同步 [docs/README.md](docs/README.md)，决策文档同步 [docs/decision/README.md](docs/decision/README.md)。
- **文件头与语言**：每个文件首行写 `# Copyright (C) 2026 Mason 朱懿`；docstring 与注释用中文，注释解释原因而非复述代码（见 C5）。
- **决策留痕**：有取舍的长期决定写进 [docs/decision/](docs/decision/README.md)，其他地方只链接不复述。

## 提交前

按 [docs/CONVENTIONS.md](docs/CONVENTIONS.md) 的 C5 逐条自检；至少确认 `pytest` 全绿、`python -m mypy` 零报错，改了接口/文档/测试清单的同步已完成。推送后 GitHub Actions 会在任意分支与 PR 上运行 `pytest --cov` 与 `python -m mypy`（见 [tests/VERIFY.md](tests/VERIFY.md#ci-自动执行)），`main` 分支保护要求检查“离线测试与类型检查”通过才能推送或合并，对管理员同样生效；日常推送步骤见 [开发者手册 · 推送与分支保护](docs/DEVELOPER.md#63-推送与分支保护)。

## 修改本文件

保持短小：只加每次会话都需要的命令、必读顺序与硬约束入口，细节一律链接到归属文档。新增规则前先确认它在归属文档里已有位置；改完运行 `pytest tests/integration/contracts/test_verify_docs.py` 确认链接与反引号引用仍然有效。
