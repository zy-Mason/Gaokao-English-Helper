# 0015 main 分支保护要求 CI 通过

- 状态：已采纳
- 日期：2026-12-25

## 背景

[0014](0014-continuous-integration.md) 接入 CI 后，`main` 仍未保护：CI 只做提示，失败提交照样能合入或推送。目标是：**不强制走 PR、不限制直接推送，但提交必须先通过 CI 才能成功合并或推送**。

## 选项与取舍

- **只要求状态检查，不要求 PR 与审核（采纳）**：`required_status_checks` 只要求 GitHub Actions 的检查“离线测试与类型检查”通过；不开启 `required_pull_request_reviews`、不设置推送人员限制，保留直接推送与可选 PR 两种路径。
- **管理员同样受保护（采纳 `enforce_admins`）**：仓库实际只有所有者一个管理员，若允许管理员绕过，保护对使用人没有约束，因此开启强制执行；同时禁止强推与删除，避免绕过检查改写历史。
- **检查必须来自 GitHub Actions**：GitHub 自动把上下文绑定到 GitHub Actions（`app_id` 15368）；实测用个人令牌写入同名 commit status 仍被拒绝（`Required status check ... was not set by the expected GitHub app.`）。
- **CI 触发从“push 到 `main`”扩展为“任意分支 push”（采纳）**：必需状态检查按提交 SHA 校验；新提交要先在其他分支跑出成功检查，才能直接快进或经 PR 合入 `main`。若只在 `main` 上触发 CI，新提交会陷入“推送被拒 → CI 不运行 → 检查永远不存在”的死锁；扩展到任意分支后，可以先推功能分支、等 CI 通过后直接快进 `main`，不强制开 PR。
- **宽松模式（`strict = false`，采纳）**：不要求 PR 分支在合并前与基线同步，减少单人维护时反复 rebase 的成本；必需检查本身仍生效。

## 决定

- `main` 启用 classic branch protection：
  - `required_status_checks`：`strict = false`，上下文“离线测试与类型检查”（GitHub Actions，`app_id` 15368）；
  - `enforce_admins = true`；
  - `required_pull_request_reviews = null`（不要求 PR 与审核）；
  - `restrictions = null`（不限制推送人员）；
  - `allow_force_pushes = false`、`allow_deletions = false`。
- `.github/workflows/ci.yml` 的 `push` 触发改为任意分支（`branches: ["**"]`），`pull_request` 触发不变。
- 直接推送新提交到 `main` 时，该提交必须已有 GitHub Actions 的成功检查；否则 GitHub 以 `GH006` 拒绝。

## 后果

- 未经 CI 通过的新提交无法推送到 `main`，也无法通过 PR 合并；管理员不能绕过。
- 可直接推送到 `main` 的只限已通过 CI 的同一个提交 SHA：通常先推送到功能分支，等 CI 绿后快进 `main`。刚在本地新建、从未推送过的提交无法一步 `git push origin main`，因为 GitHub 无法在推送前替它运行 CI。
- 仍可正常使用 PR（不要求审核），PR 的必需检查通过后即可合并。
- 强推与删除 `main` 被禁止；修改保护规则需管理员在仓库设置页或通过 API 操作。
- CI 仍只覆盖离线测试与类型检查；真实模型链路、PDF 渲染与网页 UI 仍需本地验证。

## 验证

- 在临时分支 `protection-probe` 上验证：带相同保护规则直接推送新提交被拒绝（`Required status check "离线测试与类型检查" is expected.`）；用个人令牌写入同名 commit status 仍被拒绝（`was not set by the expected GitHub app.`）。
- 启用保护后，先将提交推到功能分支跑通 CI，再把同一个 SHA 直接快进推送到 `main`，推送成功且 `main` 上的检查为绿色。
