# Copyright (C) 2026 Mason 朱懿
"""启动预检：依赖可导入性检查。"""
from src.infra import preflight


def test_dependency_check_passes_for_builtin_module():
    assert preflight.check_dependencies(("json",)) == []


def test_dependency_check_reports_missing_module():
    missing = preflight.check_dependencies(("__no_such_module__",))
    assert len(missing) == 1 and "未安装" in missing[0]
