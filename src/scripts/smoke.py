# Copyright (C) 2026 Mason 朱懿
"""自动化测试入口：等价于在仓库根目录执行 pytest，保留旧命令兼容。

用法（在仓库根目录）：
    python -m src.scripts.smoke                  # 运行全部自动化测试
    python -m src.scripts.smoke --strict-layers   # 兼容旧参数，行为相同（分层检查始终严格）
"""
from __future__ import annotations

import sys
from pathlib import Path

TESTS_DIR = Path(__file__).resolve().parent.parent.parent / "tests"


def main() -> int:
    try:
        import pytest
    except ModuleNotFoundError:
        print("未安装 pytest，请先执行：pip install -r requirements-dev.txt")
        return 1
    # --strict-layers 已收敛为始终严格，保留参数只为兼容旧命令与文档
    args = [arg for arg in sys.argv[1:] if arg != "--strict-layers"]
    return pytest.main([str(TESTS_DIR), *args])


if __name__ == "__main__":
    sys.exit(main())
