# 0010 工作目录不强制 images

- **状态**：已采纳
- **日期**：2026-12-23

## 背景

工作目录里需要 `images/` 放待识别图片。早期设想是“目录里必须有 `images/` 才算合法工作目录”，但用户第一次使用时往往只有一个空目录或一个存放照片的普通目录，强制要求会把他们挡在门外。

## 选项与取舍

- **强制目录含 `images/`**：校验简单；但首次使用门槛高，用户要先手动建目录、拷图片，命令行与 Web 都要额外指导。
- **不强制 images（选择）**：`validate_workspace` 只校验目录存在、且已有 `images` 时必须是文件夹；入口在 `images` 缺失时先问图片来源目录，由 `infra.io.copy_images` 把来源目录下一层的图片复制进 `<工作目录>/images`，复制成功后才 `prepare_workspace` 统一创建目录并切换全局工作目录。代价是入口多了询问与复制失败重试的分支。

## 决定

工作目录不强制预先存在 `images/`：只校验目录存在、已有 `images` 时必须是文件夹；缺 `images` 时询问图片来源目录，先把图片复制进工作目录（只复制不移动；先落临时目录、全部成功后整体移入，失败不留半截图片或空目录），成功后再切换工作目录；复制失败不改工作目录，CLI 提示后重问来源目录，Web 保持 busy 直到复制结束并提示失败原因。

## 后果

- 首次使用可以直接选空目录或照片目录，由入口引导完成图片复制。
- 复制失败不会留下半截 `images/` 或切换工作目录，用户可以重试。
- 工作目录仍是进程级单例，切换规则与运行中拒绝切换的约束不变。

## 验证

- `tests/integration/app/test_workspace_setup.py`：命令行工作目录设置、缺 `images` 询问来源、非法来源/复制失败重输且不切换。
- `tests/integration/app/test_workspace_setup_private.py`：Web 复制失败与成功时的 busy 状态、通知与目录切换。
- `tests/unit/infra/test_paths.py`、`tests/unit/infra/test_io.py`：`validate_workspace`、`prepare_workspace`、`copy_images` 边界。
