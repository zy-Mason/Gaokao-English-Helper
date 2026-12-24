# 0009 统一日志不破坏界面输出

- **状态**：已采纳
- **日期**：2026-12-23

## 背景

程序同时有面向用户的界面文案（菜单提示、进度、错误提示）和面向排查的诊断日志。早期 CLI 用 `print` 输出界面文案，Web 端截流 `sys.stdout` 显示到页面，导致界面文案与日志双轨、顺序错乱、去重逻辑复杂。

## 选项与取舍

- **界面文案继续 `print`，诊断走 logging，Web 截流 stdout**：改动小；但两套输出通道难以统一，Web 截流脆弱，日志级别与文件落盘也难一致。
- **统一日志通道（选择）**：界面文案统一调用 `infra.log.ui_log()`，诊断日志用 `logging.getLogger(__name__)`；CLI 控制台由 stdout 处理器原样输出界面文案正文，stderr 输出诊断日志（默认 WARNING），文件写工作目录 `data/logs/geh.log`（1MB × 3 份轮转）；Web 端只消费日志，由 `_WebLogHandler` 把界面文案与诊断日志写入页面。代价是 `llm` 不能 import `infra.log`，以保持零内部依赖。

## 决定

界面文案与诊断日志统一走 `infra.log` 与标准库 `logging`：stdout 只放行界面文案并原样输出正文，stderr 输出其余诊断日志，文件处理器写工作目录日志；并发任务用 `infra.log.task_context` 绑定任务标识。Web 端只消费日志，不再截流 `sys.stdout` 或做文案去重。

## 后果

- CLI 观感与原先 `print` 一致，但日志可以同时落盘与按级别过滤。
- Web 端界面文案与诊断日志只有一个来源，不再有双轨与去重逻辑。
- `llm` 只用标准库 `logging`，不 import `infra.log`，保持第 0 层零内部依赖。

## 验证

- `tests/unit/infra/test_log.py`、`tests/unit/infra/test_log_private.py`：级别、环境变量、stdout/stderr 分流、文件轮转、任务上下文。
- `tests/integration/flows/test_logging_flow.py`：任务上下文前缀写入日志文件与 PDF 失败记录。
- `tests/integration/app/test_web_logging_private.py`、`tests/integration/llm/test_client_logging_private.py`：Web 日志格式化与客户端日志字段。
