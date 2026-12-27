# AGENTS.md

本文件是 agent 在本仓库工作的常驻入口：只放每次会话都要知道的命令与阅读顺序，其他内容一律链接到唯一归属文档，不在这里复述。

## 项目

高考英语单词助手（Gaokao-English-Helper）：把词汇书照片 OCR 成词条 → 打分 → 让模型写故事 → 生成默写版与写作整理 → 输出 Markdown / PDF。Python 3.11，**双入口**：`src/main_cli.py` 是交互式命令行入口，`src/main_headless.py` 读取任务 JSON 无人值守执行，业务逻辑在 `flows` 层。

## 阅读顺序

改代码时按 [项目规范](docs/CONVENTIONS.md) → [开发者手册](docs/DEVELOPER.md) → 所属包 README 的顺序读；硬约束与提交前自检只在 CONVENTIONS，架构、数据契约、扩展指南与推送流程只在 DEVELOPER，测试约定只在 [tests/README.md](tests/README.md)，门禁与 CI 只在 [tests/VERIFY.md](tests/VERIFY.md)，设计取舍只在[决策索引](docs/decision/README.md)，完整导航见 [docs/README.md](docs/README.md)。

## 常用命令

```powershell
pytest                                   # 默认离线测试（unit + integration，含 verify 门禁）
pytest -m unit                           # 只跑单元测试
pytest -m integration                    # 只跑集成测试
pytest --cov                             # 覆盖率门禁（需安装 pytest-cov）
python -m mypy                           # 类型检查，必须 0 报错
pytest tests/live                        # 在线测试，需真实 API Key，人工按需运行
python -m src.main_headless <任务 JSON 绝对路径>   # 无人值守执行任务清单
```

## 提交前

按 [CONVENTIONS · W1](docs/CONVENTIONS.md#w1-提交前自检) 逐条自检，至少确认 `pytest` 全绿、`python -m mypy` 零报错。CI 与分支保护见 [tests/VERIFY.md · CI 自动执行](tests/VERIFY.md#ci-自动执行)，推送步骤见 [DEVELOPER · 推送与分支保护](docs/DEVELOPER.md#63-推送与分支保护)。

## 修改本文件

保持短小：只加每次会话都需要的命令、阅读顺序与入口链接，不复述规则细节；新增规则前先确认它在归属文档里已有位置。改完运行 `pytest tests/integration/contracts/test_verify_docs.py` 确认链接与反引号引用仍然有效。
