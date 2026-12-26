# 0010 工作目录不强制 images

- **状态**：已采纳
- **日期**：2026-12-23

## 背景

工作目录里需要 `images/` 放待识别图片。早期设想是“目录里必须有 `images/` 才算合法工作目录”，但用户第一次使用时往往只有一个空目录或一个存放照片的普通目录，强制要求会把他们挡在门外。

## 选项与取舍

- **强制目录含 `images/`**：校验简单；但首次使用门槛高，用户要先手动建目录、拷图片，命令行与 Web 都要额外指导。
- **不强制 images（选择）**：`validate_workspace` 只校验目录存在、且已有 `images` 时必须是文件夹，缺 `images` 时由入口询问图片来源并复制进工作目录。代价是入口多了询问与复制失败重试的分支，且复制失败不能影响工作目录状态。

## 决定

工作目录不强制预先存在 `images/`：目录存在即可，缺 `images` 时先由入口引导把来源图片复制进工作目录，复制成功后才切换全局工作目录；复制失败保持原工作目录不变。复制的原子性与失败处理属于入口与 `infra.io.copy_images` 的实现，不写进目录校验规则。

## 后果

- 首次使用可以直接选空目录或照片目录，由入口引导完成图片复制。
- 复制失败不会留下半截 `images/` 或切换工作目录，用户可以重试。
- 工作目录仍是进程级单例，切换规则与运行中拒绝切换的约束不变。

## 验证

- `tests/integration/app/test_workspace_setup.py`：命令行工作目录设置、缺 `images` 询问来源、非法来源/复制失败重输且不切换。
- `tests/integration/app/test_workspace_setup_private.py`：Web 复制失败与成功时的 busy 状态、通知与目录切换。
- `tests/unit/infra/test_paths.py`、`tests/unit/infra/test_io.py`：`validate_workspace`、`prepare_workspace`、`copy_images` 边界。
