# 0005 路径沙箱

- **状态**：已采纳
- **日期**：2026-12-23

## 背景

用户可以手输工作目录、md 路径、图片来源目录等路径。如果业务层直接拼路径或信任输入，可能读写工作目录之外的文件，也容易在多个模块里出现不一致的路径规则。

## 选项与取舍

- **直接拼路径 / 信任用户输入**：实现快；但路径规则分散、越界访问无法统一拦截，测试也难覆盖。
- **路径沙箱（选择）**：所有手输路径先经 `infra.paths.ensure_in_workspace` 校验，越界抛 `ValueError` 由上层提示；派生路径一律从 `infra.paths` 取，不在业务层拼字符串。代价是新增路径时要先在 `infra.paths` 增加派生函数。

## 决定

所有手输路径都经 `infra.paths.ensure_in_workspace` 做沙箱校验；工作目录的派生路径统一从 `infra.paths` 获取，业务层不直接拼路径。

## 后果

- 越界路径在进入业务逻辑前就被拦截，错误由入口统一提示。
- 新增工作目录子目录时只在 `infra.paths` 增加派生函数，并在 `ask_workspace` 里按需 `makedirs`。

## 验证

- `tests/unit/infra/test_paths.py`：`unique_path`、`validate_workspace`、`prepare_workspace`、`ensure_in_workspace` 等边界。
- `tests/integration/app/test_workspace_setup.py`、`tests/integration/app/test_workspace_setup_private.py`：命令行与 Web 的工作目录设置与越界处理。
