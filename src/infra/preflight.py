# Copyright (C) 2026 Mason 朱懿
"""启动前依赖预检：检查命令行入口所需的第三方依赖是否已安装且可导入。

只依赖标准库：预检必须在业务模块导入之前执行，即使 openai 等依赖没装也要能
跑起来并给出可读提示。Key 与配置文件校验依赖工作目录，移到选定工作目录之后
由 infra.config 完成。入口只在 __main__ 分支调用，被测试导入时不触发。
"""
import importlib

__all__ = [
    "REQUIRED_MODULES", "check_dependencies", "run_dependency_check",
]

# 命令行入口必需的第三方导入名
REQUIRED_MODULES: tuple[str, ...] = ("openai", "pdfpecker")


def check_dependencies(modules: tuple[str, ...]) -> list[str]:
    """逐个尝试导入第三方模块，返回缺失或导入失败的说明；全部可用返回空列表。

        Args:
            modules: 需要逐个尝试导入的第三方模块名元组。

        Returns:
            缺失或导入失败的说明列表；全部可用时返回空列表。
    """
    problems: list[str] = []
    for name in modules:
        try:
            importlib.import_module(name)
        except ModuleNotFoundError as exc:
            if exc.name == name:
                problems.append(f"{name}（未安装）")
            else:
                problems.append(f"{name}（缺少依赖 {exc.name}）")
        except Exception as exc:
            problems.append(f"{name}（导入失败：{exc}）")
    return problems


def run_dependency_check() -> None:
    """检查命令行入口所需依赖；通过打印结果返回，缺失或导入失败打印原因并 SystemExit(1)。

        Returns:
            无返回值；全部通过时打印检查结果，有缺失时打印原因并抛 SystemExit(1)。
    """
    modules = REQUIRED_MODULES
    problems = check_dependencies(modules)
    if problems:
        print(f"启动前依赖检查未通过：第三方依赖不可用：{'、'.join(problems)}")
        print("修复：在仓库根目录执行 python -m pip install -r src/requirements.txt")
        raise SystemExit(1)
    print(f"启动前依赖检查：第三方依赖通过（{'、'.join(modules)}）")
