# 0014 接入 GitHub Actions 持续集成

- 状态：已采纳
- 日期：2026-12-25

## 背景

仓库门禁此前只靠本地 `pytest`、`pytest --cov` 与 `python -m mypy` 执行，C2.6 标注“CI 尚未接入”；推送与 PR 没有统一检查，质量依赖自觉。仓库托管在 GitHub，需要一套无需额外账号与运维的自动检查。

## 选项与取舍

- **GitHub Actions vs 外部 CI（采纳 GitHub Actions）**：仓库已在 GitHub，无需接入第三方服务或额外密钥，PR 状态与检查结果原生联动。
- **只运行已有门禁，不新增规则（采纳）**：CI 只执行既有门禁，阈值与规则仍只在 `.coveragerc`、`mypy.ini` 和测试里维护，避免本地与 CI 两套标准漂移。
- **只装 `src/requirements-dev.txt`，不装运行时依赖（采纳）**：`openai` / `nicegui` 已在 `tests/conftest.py` 用 stub 隔离，`pdfpecker` 懒加载，离线测试本就不需要它们；安装快、更稳定，也正好验证 C2.7“不装依赖环境零报错”。
- **单一 Python 3.11 vs 多版本矩阵（采纳单一 3.11）**：`mypy.ini` 目标与项目运行环境都是 3.11；多版本矩阵增加耗时，需要支持新版本时再扩展。
- **ubuntu-latest vs Windows（采纳 ubuntu）**：离线测试在 Linux 沙箱与本地均已通过，`ubuntu-latest` 启动快、pip 缓存成熟；字体差异只影响 PDF 渲染，不在离线测试范围内。
- **不跑 `tests/live`（采纳）**：在线测试消耗额度且需要真实 Key，CI 不保存任何模型 API 凭证。

## 决定

采用 GitHub Actions 执行现有离线门禁，不新建第二套标准、不安装运行时依赖、不运行在线测试。触发条件、运行环境与检查命令见[门禁清单 · CI 自动执行](../../tests/VERIFY.md#ci-自动执行)。

## 后果

- 每次推送与 PR 自动得到红/绿状态；合入前必须让 CI 通过，失败可从日志直接定位到测试或类型问题。
- 离线测试与 mypy 必须持续保持“不装运行时依赖零报错”；若未来测试真的需要 `openai` / `nicegui` / `pdfpecker`，需先更新工作流与本决策。
- 真实模型链路、PDF 渲染与网页 UI 仍不在 CI 覆盖范围内，发布前仍需人工验证。
- 升级 Python 版本时需同步 `mypy.ini`、工作流与相关文档。

## 验证

- 在干净虚拟环境中只安装 `src/requirements-dev.txt`，运行[门禁清单 · CI 自动执行](../../tests/VERIFY.md#ci-自动执行)中列出的等价命令均通过。
