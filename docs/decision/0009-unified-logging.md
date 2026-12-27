# 0009 统一日志不破坏界面输出

- **状态**：已采纳
- **日期**：2026-12-23

## 背景

程序同时有面向用户的界面文案（菜单提示、进度、错误提示）和面向排查的诊断日志。早期 CLI 用 `print` 输出界面文案，诊断走 `logging`，导致界面文案与日志双轨、顺序错乱、级别与落盘规则难以统一。

## 选项与取舍

- **界面文案继续 `print`，诊断走 logging**：改动小；但两套输出通道难以统一，日志级别与文件落盘也难一致。
- **统一日志通道（选择）**：界面文案统一调用 `infra.log.ui_log()`，诊断日志用 `logging.getLogger(__name__)`；CLI 控制台由 stdout 处理器原样输出界面文案正文，stderr 按 `GEH_LOG_LEVEL` 输出诊断日志（默认 WARNING）；文件处理器在工作目录 `data/logs` 下分文件全量记录。代价是 `llm` 不能 import `infra.log`，以保持零内部依赖。

## 决定

界面文案与诊断日志统一走 `infra.log` 与标准库 `logging`：stdout 只放行界面文案并原样输出正文，stderr 输出其余诊断日志，文件处理器写工作目录日志；并发任务用 `infra.log.task_context` 绑定任务标识。

`GEH_LOG_LEVEL` 只决定终端诊断输出看到什么级别（`OFF`/`NONE` 关闭终端诊断），不影响文件记录：工作目录 `data/logs/` 下的四个日志文件始终按 DEBUG 及以上全量写入，按用途分文件：

- `geh.log`：主日志（流程输出、耗时摘要、模型调用摘要、错误），1MB × 3 份轮转；
- `model.log`：模型完整输入与输出（提示词、回答、推理、token 用量，不截断），以 `channel="model"` 标记分流，不进终端与主日志，10MB × 5 份轮转；
- `timing.log`：只收带 `timing` 标记的耗时记录，1MB × 3 份轮转；
- `error.log`：只收 ERROR 及以上级别与异常堆栈，1MB × 3 份轮转。

`llm` 不 import `infra.log`，模型日志的通道标记常量在其客户端内单独定义。

## 后果

- CLI 观感与原先 `print` 一致，但日志同时全量落盘，并按用途拆成四个文件便于复盘。
- `GEH_LOG_LEVEL` 只影响终端诊断显示，文件永远保留完整记录（含 DEBUG 与模型全文）。
- `llm` 只用标准库 `logging`，不 import `infra.log`，保持第 0 层零内部依赖。

## 验证

- `tests/unit/infra/test_log.py`、`tests/unit/infra/test_log_private.py`：终端级别、四个日志文件的过滤与轮转、任务上下文、`elapsed` 耗时标记。
- `tests/integration/flows/test_logging_flow.py`：任务上下文前缀写入日志文件与 PDF 失败记录。
- `tests/integration/llm/test_client_logging_private.py`：客户端日志字段（模型输入、回答、推理、token 用量、失败堆栈）。
