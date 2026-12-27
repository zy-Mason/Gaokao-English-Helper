# Copyright (C) 2026 Mason 朱懿
"""Headless 入口：读取任务 JSON 并顺序执行，stdout 输出 JSON 摘要，失败返回非零退出码。

用法：python -m src.main_headless <任务 JSON 绝对路径>
"""
import asyncio
import json
import sys
from collections.abc import Sequence

__all__ = ["main"]

# 相对导入要求本文件作为 src 包的子模块导入；被当脚本直接跑时 __package__ 为空
if __package__ in {None, ""}:
    raise SystemExit(
        "请在仓库根目录用模块方式启动：python -m src.main_headless <任务 JSON 绝对路径>")

from .infra.preflight import REQUIRED_MODULES, check_dependencies

_EXIT_OK = 0
_EXIT_SETUP = 1
_EXIT_PLAN = 2
_EXIT_EXECUTION = 3


def _fail(stage: str, error: str, code: int) -> int:
    """向 stdout 输出失败摘要 JSON、向 stderr 输出错误说明并返回退出码。

        Args:
            stage: 失败阶段标识（parse / setup 等）。
            error: 错误说明。
            code: 进程退出码。

        Returns:
            传入的退出码。
    """
    payload = {"ok": False, "stage": stage, "error": error, "tasks": []}
    print(json.dumps(payload, ensure_ascii=False))
    print(error, file=sys.stderr)
    return code


def main(argv: Sequence[str] | None = None) -> int:
    """解析参数、加载并执行任务 JSON，把 JSON 摘要写到 stdout 并返回进程退出码。

        依赖检查在任何业务模块导入之前完成；执行期间界面文案改写到 stderr，
        保证 stdout 只有一份机器可读的 JSON 摘要。

        Args:
            argv: 命令行参数列表；为 None 时取 sys.argv[1:]。

        Returns:
            进程退出码：0 成功，1 依赖 / 工作目录 / 配置失败，2 任务 JSON 无效，
            3 任务执行失败。
    """
    args = list(sys.argv[1:] if argv is None else argv)
    if len(args) != 1:
        return _fail("parse", "用法：python -m src.main_headless <任务 JSON 绝对路径>",
                     _EXIT_PLAN)
    problems = check_dependencies(REQUIRED_MODULES)
    if problems:
        return _fail("setup", f"启动前依赖检查未通过：{'、'.join(problems)}",
                     _EXIT_SETUP)
    from .flows.headless import (TaskError, build_plan, execute_plan,
                                 read_task_json, summary_payload, validate_task_file)
    raw_path = args[0].strip().strip('"')
    try:
        data = read_task_json(raw_path)
        plan = build_plan(data)
        validate_task_file(raw_path, plan)
    except TaskError as exc:
        return _fail("parse", str(exc), _EXIT_PLAN)
    real_stdout = sys.stdout
    sys.stdout = sys.stderr
    try:
        from .infra.log import configure_logging
        configure_logging()
        result = asyncio.run(execute_plan(plan))
    finally:
        sys.stdout = real_stdout
    print(json.dumps(summary_payload(result), ensure_ascii=False))
    if not result.ok:
        print(f"任务失败：{result.error}", file=sys.stderr)
        return _EXIT_EXECUTION if result.stage == "execute" else _EXIT_SETUP
    return _EXIT_OK


if __name__ == "__main__":
    raise SystemExit(main())
