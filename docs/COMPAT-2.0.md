# 2.0 兼容清理清单（COMPAT-2.0）

> 导航：[项目文档导航](README.md)｜[项目规范](CONVENTIONS.md)｜[开发者手册](DEVELOPER.md)

本文件集中记录 1.x 为兼容旧版本保留的代码，供升级到 2.0 时一次性移除。代码、测试中的兼容点都用 `# COMPAT-2.0(<id>)` 注释标记，统一搜索 `COMPAT-2.0` 即可定位。

## 2.0 移除步骤

1. 全仓搜索兼容标记：`grep -rn "COMPAT-2.0" src tests`。
2. 按下方清单删除对应的兼容代码块、`src/infra/compat.py` 整个模块与兼容测试。
3. 删除本文件，并从 `docs/README.md` 的文档导航中摘除本条目；同步 `docs/decision` 里已采纳决策的事实描述。

## 兼容项清单

| ID | 涉及位置 | 移除动作 |
| --- | --- | --- |
| `legacy-images-migration` | `src/infra/compat.py`、`src/infra/paths.py`、`src/main_cli.py`、`src/flows/headless.py`、`tests/unit/infra/test_compat.py`、`tests/unit/infra/test_paths.py`、`tests/unit/flows/test_headless.py`、`tests/integration/app/test_workspace_setup.py` | 删除旧版 `<工作目录>/images` 探测、`validate_workspace` 检查、`prepare_workspace` 搬迁调用、入口已有素材判断与对应迁移测试；只保留 `data/source` |
| `legacy-headless-image-source` | `src/flows/headless.py`（顶层字段、解析、校验、展示、复制）、`src/infra/io.py` 的 `include_text` 参数、`tests/unit/flows/test_headless.py`、`tests/unit/infra/test_io.py`、`tests/integration/flows/test_headless_flow.py` | 删除 `image_source` 字段及分支、`include_text=False` 的旧图片复制分支与对应测试；`source_dir` 成为唯一来源字段 |

## 兼容行为说明

- 旧版 `<工作目录>/images` 会在 `prepare_workspace` 时自动搬迁合并进 `data/source`：内容相同去重，同名不同内容给旧文件加 `_legacy` 后缀，失败项保留在旧目录。迁移保留旧子目录结构，而素材扫描只覆盖 `data/source` 下一层，子目录里的旧素材需手动移到顶层。
- 旧 headless 任务 JSON 的 `image_source` 继续可用，与 `source_dir` 互斥；提供时会校验目录存在且含图片并在执行前只复制图片。不带来源时，工作目录的 `data/source` 或旧版 `images` 下需有至少一个受支持素材。
- headless 任务 JSON 的 `full` 动作已移除，不属于兼容保留项；等价写法是按顺序写 `ocr`、`rank`、`writing`、`story`、`merge`。
