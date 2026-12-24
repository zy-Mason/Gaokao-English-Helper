# 0002 单事件循环与客户端单例

- **状态**：已采纳
- **日期**：2026-12-23

## 背景

`llm.client` 使用 `AsyncOpenAI`，它内部维护连接池。若每个流程都新建客户端或反复调用 `asyncio.run`，连接池会被反复创建与销毁，既浪费资源，也让并发控制与配置应用变得分散。

## 选项与取舍

- **每个流程新建客户端 / 事件循环**：隔离性好，单个流程失败不影响其他流程；但连接池无法复用，配置更新要在多处同步，异步任务也容易跨循环出错。
- **进程级单例 + 单事件循环（选择）**：整个进程只保留一个 `AsyncOpenAI` 客户端，只在入口的 `__main__` 调用一次 `asyncio.run`；配置由 `llm.client.configure` 统一更新。代价是全局状态需要测试夹具在用例间复位，Web 端同时只服务一个工作目录。

## 决定

整个进程共用一个事件循环与一个 `AsyncOpenAI` 客户端；`asyncio.run` 只出现在入口的 `__main__` 中一次。流程内部需要并发时用 `asyncio.gather` 与 `Semaphore`，不自行创建事件循环。

## 后果

- 客户端连接池可跨流程复用，配置更新集中到 `llm.client.configure`。
- 测试必须隔离全局客户端与事件循环状态；Web 端与 CLI 共用同一套 `flows` 代码，不能在流程里再起事件循环。

## 验证

- `tests/unit/infra/test_config.py`、`tests/integration/app/test_workspace_config.py`：配置解析与应用到客户端的链路。
- `tests/integration/llm/test_client_logging_private.py`：客户端配置更新与日志行为。
