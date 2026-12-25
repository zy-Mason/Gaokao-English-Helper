# dev/ —— 手动调试脚本

> 导航：[src 总览](../README.md)｜[项目规范](../../docs/CONVENTIONS.md)｜[开发者手册](../../docs/DEVELOPER.md)

这里放**不参与业务流程、也不进离线测试**的小脚本：它们真实调用模型，只用来人工看输出。

## 运行方式

```powershell
$env:DEEPSEEK_API_KEY = "sk-xxxx"
python -m src.dev.ai           # 也要在仓库根目录用 -m 方式跑
```

必须先设置真实 Key；脚本会把结果打到标准输出，不做断言。与 `tests/live/` 的分工：`tests/live/` 是 pytest 用例、由人工显式运行；`src/dev/` 是随手脚本、想看什么改什么。

## 脚本一览

| 脚本 | 用途 |
| --- | --- |
| `ai.py` | 验证模型连通性与 `ask_ai_notool` 的基本调用 |
| `dsocr.py` | 识别指定图片（命令行参数或 `DSOCR_IMAGE`），验证 OCR 链路 |
| `word_jsoner.py` | 用 `samples.SAMPLE_OCR_TEXT` 验证拆词 JSON 输出 |
| `samples.py` | `word_jsoner` 使用的样例笔记文本 |

`dsocr.py` 的图片来自命令行第一个参数（`python -m src.dev.dsocr src/dev/test.jpg`），没有参数时读环境变量 `DSOCR_IMAGE`，两者都没有就提示用法并退出。

## 约定

- 本包不参与分层检查（`tests/integration/contracts/test_verify_layers.py` 跳过 `dev/`），脚本可按需 import 内部模块；业务逻辑仍要落到 `flows/` 或 `infra/`。
- 其余规范照常：文件头、模块 docstring、`__all__` 齐全且真实；入口写成私有 `async def _main()` + `__main__` 调用，所以 `__all__ = []`。
- 默认 `pytest` 不收集本目录，也不强制有测试。
