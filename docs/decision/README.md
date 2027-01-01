# 决策记录（docs/decision）

> 返回：[项目文档导航](../README.md)｜[项目规范](../CONVENTIONS.md)｜[开发者手册](../DEVELOPER.md)

本目录记录有长期影响的设计决策：为什么这样定、考虑过哪些选项、放弃了什么、带来什么后果、怎么验证。这里只写“为什么”，不复述“现在必须遵守什么”或“当前怎么用”。

## 与规范、开发者手册的分工

结论落到代码与规范里，理由留在本目录，其他文档需要解释时链接过来；完整的文档分工见 [项目规范 · C3 文档规范](../CONVENTIONS.md#c3-文档规范)。同一事实只在一处维护。

## 何时写

- 只写影响多个模块、长期维护成本高或难以回退、后来者容易问“为什么这样”的决定。
- 单个功能的字段、格式、交互细节不单独立项（写进代码、测试或开发者手册）；纯机械改动、局部实现细节、可随时回退的小调整不写。
- 同一主题的相邻决定合并为一篇，避免一个功能拆出多篇记录。

## 命名与格式

- 文件名：`NNNN-短横线主题.md`，编号四位递增，不复用。
- 每条包含：状态、日期、背景、选项与取舍、决定、后果、验证。
- 状态取值：已采纳 / 已替代 / 已拒绝。已采纳的记录必须随实现保持事实准确（结论变了就更新或标为已替代）；被替代的记录保留，不删除，在新记录里说明替代关系。

## 索引

| 编号 | 决策 | 状态 |
| --- | --- | --- |
| [0001](0001-pdfpecker-lazy-load.md) | pdfpecker 懒加载 | 已采纳 |
| [0002](0002-single-event-loop-client-singleton.md) | 单事件循环与客户端单例 | 已采纳 |
| [0003](0003-no-lock-on-ocr-write.md) | 识别落盘不加锁 | 已采纳 |
| [0004](0004-blocking-calls-in-thread.md) | 同步阻塞调用进线程 | 已采纳 |
| [0005](0005-path-sandbox.md) | 路径沙箱 | 已替代 |
| [0006](0006-idempotency-first.md) | 幂等优先 | 已采纳 |
| [0007](0007-two-layer-retry.md) | 两层容错、职责正交 | 已采纳 |
| [0008](0008-isolate-flow-failures.md) | 单流程失败不退出 | 已采纳 |
| [0009](0009-unified-logging.md) | 统一日志不破坏界面输出 | 已采纳 |
| [0010](0010-workspace-without-images.md) | 工作目录不强制素材 | 已采纳 |
| [0011](0011-stable-story-system-prompt.md) | 写故事时保持 system 提示词稳定 | 已采纳 |
| [0012](0012-story-vocab-checklist.md) | 写故事后追问词汇清单并落盘复用 | 已采纳 |
| [0013](0013-story-vocab-table.md) | 故事词汇清单以表格附在故事末尾 | 已采纳 |
| [0014](0014-continuous-integration.md) | 接入 GitHub Actions 持续集成 | 已采纳 |
| [0015](0015-main-branch-protection.md) | main 分支保护要求 CI 通过 | 已采纳 |
| [0016](0016-docs-no-inventory.md) | 文档不列流水账，接口细节以代码内文档为准 | 已采纳 |
| [0017](0017-story-names-override.md) | 故事人名候选池由 settings 完全替换 | 已采纳 |
| [0018](0018-prompt-files.md) | 提示词改为填写文件路径 | 已采纳 |
| [0019](0019-headless-entry.md) | Headless 入口与任务 JSON | 已采纳 |
| [0020](0020-workspace-boundary.md) | 工作目录边界与外部输入 | 已采纳 |
| [0021](0021-unified-source-dir.md) | 统一素材目录、文本导入与移除 full | 已采纳 |
