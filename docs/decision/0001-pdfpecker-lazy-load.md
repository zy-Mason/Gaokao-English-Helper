# 0001 pdfpecker 懒加载

- **状态**：已采纳
- **日期**：2026-12-23

## 背景

`pdfpecker` 只在实际把 Markdown 转 PDF 时才需要，而且它不随测试依赖安装。业务模块一旦在顶层 import 它，离线环境与未安装该依赖的用户连导入业务模块、跑离线测试都会失败。

## 选项与取舍

- **顶层 import**：代码简单，导入时就能发现依赖缺失；但会把 `pdfpecker` 拖进所有导入链，离线测试必须安装它或注入 stub，且“缺依赖时只影响转 PDF”的边界被破坏。
- **懒加载（选择）**：把 import 放到真正转 PDF 的函数内部；导入业务模块不触发，启动预检或实际转 PDF 时才检查依赖。代价是依赖缺失要到运行到该功能时才暴露，由入口的依赖预检提前提示。

## 决定

业务模块导入时不加载 `pdfpecker`，只有入口启动预检校验依赖或真正转 PDF 时才导入。`infra.pdf.md_to_pdf` 在函数内懒加载它。

## 后果

- 离线测试与导入链不依赖 `pdfpecker`；`tests/conftest.py` 因此不需要为它注入 stub。
- 入口的依赖预检必须在导入业务代码之前运行，否则缺依赖提示会退化成导入错误。

## 验证

- `tests/integration/contracts/test_verify_import_chain.py`：导入全部业务模块与两个入口后断言 `"pdfpecker" not in sys.modules`。
- `tests/unit/infra/test_pdf.py`：注入假 `pdfpecker` 模块验证转换调用与落盘。
