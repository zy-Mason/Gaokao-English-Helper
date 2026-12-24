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

| 脚本 | 用途 | 公开接口 |
| --- | --- | --- |
| `ai.py` | 验证模型连通性与 `ask_ai_notool` 的基本调用 | `__all__ = []`（入口是私有 `_main`） |
| `dsocr.py` | 识别指定图片（命令行参数或 `DSOCR_IMAGE`），验证 OCR 链路 | `__all__ = []`（入口是私有 `_main`） |
| `word_jsoner.py` | 用 `samples.SAMPLE_OCR_TEXT` 验证拆词 JSON 输出 | `__all__ = []`（入口是私有 `_main`） |
| `samples.py` | `word_jsoner` 使用的样例笔记文本 | `SAMPLE_OCR_TEXT` |

`dsocr.py` 的图片来自命令行第一个参数（`python -m src.dev.dsocr src/dev/test.jpg`），
没有参数时读环境变量 `DSOCR_IMAGE`，两者都没有就提示用法并退出。`test.jpg` 是随仓库保留的样例图，
与脚本同目录；取图逻辑由 `tests/unit/dev/test_dev_dsocr_private.py` 覆盖。

## 约定

- 本包**不参与分层检查**（`tests/integration/contracts/test_verify_layers.py` 跳过 `dev/`），脚本可以按需 import 任意内部模块；但也正因如此，别把业务逻辑写在这里，验证完的逻辑要落到 `flows/` / `infra/`。
- 其余规范一个都不少：文件首行版权声明、模块 docstring、`__all__` 齐全且只列真实存在的名称（`tests/integration/contracts/test_verify_public_api.py` 会扫 `dev/`）。
- 脚本入口统一写成私有 `async def _main()` + `if __name__ == "__main__": asyncio.run(_main())`，所以 `__all__` 里没有公开函数。
- 默认 `pytest` 不收集本目录（它不在 `pytest.ini` 的 `testpaths` 里），也不强制有测试。
