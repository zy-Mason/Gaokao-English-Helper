# Copyright (C) 2026 Mason 朱懿
"""配置文件（geh_settings.json）的查找、校验、模板生成与 API Key 有效性检查。

从工作目录开始逐级向上查找，命中第一个文件即停止；字段固定为 api_key、base_url、
model、prompts、story_names，不写 version。空字符串语义：api_key 回退到环境变量
DEEPSEEK_API_KEY，base_url / model / prompts 使用内置值；prompts 的每个键填写提示词
文件的绝对路径（.md / .txt），这里读入正文并按 key 独立覆盖，文件缺失、后缀不符或
内容为空都在读取配置时报错；story_names 为空数组时回退内置人名候选池。只依赖标准库
与同层 infra.log 的计时工具，不依赖第三方库；入口在设置工作目录后调用并负责把结果
应用到 llm 层。
"""
import json
import logging
import os
import urllib.error
import urllib.request
from dataclasses import dataclass, field
from typing import Any
from urllib.parse import urlsplit

from .log import elapsed

__all__ = [
    "API_KEY_ENV", "API_KEY_TIMEOUT", "CONFIG_FILENAME", "DEFAULT_BASE_URL",
    "DEFAULT_MODEL", "PROMPT_KEYS", "TOP_LEVEL_KEYS",
    "ConfigCheckResult", "ConfigError", "KeyCheckResult", "Settings",
    "build_template", "check_api_key", "check_workspace_config",
    "create_template", "discover_config", "guide_text", "load_config",
    "resolve_settings",
]

_LOGGER = logging.getLogger(__name__)

CONFIG_FILENAME = "geh_settings.json"
API_KEY_ENV = "DEEPSEEK_API_KEY"
# 与 llm/client.py 的初始值保持一致
DEFAULT_BASE_URL = "https://api.deepseek.com/"
DEFAULT_MODEL = "deepseek-flash"
PROMPT_KEYS: tuple[str, ...] = (
    "ocrer", "jsoner", "ranker", "translator", "story_maker","writing_picker")
TOP_LEVEL_KEYS: frozenset[str] = frozenset(
    {"api_key", "base_url", "model", "prompts", "story_names"})
API_KEY_TIMEOUT = 10.0
_PROMPT_FILE_SUFFIXES = (".md", ".txt")


class ConfigError(ValueError):
    """配置文件读取、解析、字段校验或模板写入错误。"""


@dataclass(frozen=True)
class Settings:
    """解析后的生效配置；path 为实际命中的配置文件路径，未命中时为 None。

    prompts 的值是从提示词文件读入的正文（配置文件里填的是 .md / .txt 绝对路径）；
    story_names 为故事人名候选池的完全替换列表，空元组表示回退内置候选池。
    """
    path: str | None
    api_key: str
    base_url: str
    model: str
    prompts: dict[str, str] = field(default_factory=dict)
    story_names: tuple[str, ...] = field(default_factory=tuple)


@dataclass(frozen=True)
class KeyCheckResult:
    """Key 校验结果：kind 取 ok / missing / invalid / insufficient / http_error / network。"""
    kind: str
    message: str

    @property
    def ok(self) -> bool:
        """校验结论 kind 为 ok 时返回 True。

            Returns:
                API Key 校验通过时返回 True，其余情况返回 False。
        """
        return self.kind == "ok"


@dataclass(frozen=True)
class ConfigCheckResult:
    """工作目录配置校验结果；失败时 error 为原因，config_path 为命中的配置路径。"""
    ok: bool
    settings: Settings | None
    error: str
    config_path: str | None
    created_template: str | None


def discover_config(workspace_root: str) -> str | None:
    """从工作目录的绝对路径逐级向上查找 geh_settings.json，命中第一个文件即停止。

        Args:
            workspace_root: 起始工作目录路径。

        Returns:
            命中的 geh_settings.json 绝对路径；一直查到根目录仍未找到时返回 None。
    """
    current = os.path.abspath(workspace_root)
    while True:
        candidate = os.path.join(current, CONFIG_FILENAME)
        if os.path.isfile(candidate):
            return candidate
        parent = os.path.dirname(current)
        if parent == current:
            return None
        current = parent


def load_config(path: str) -> dict[str, Any]:
    """读取并校验配置文件结构，返回原始字段字典；语法、未知字段、类型错误均抛 ConfigError。

        Args:
            path: 配置文件路径。

        Returns:
            原始配置字段字典；语法、未知字段或类型错误时抛 ConfigError。
    """
    try:
        with open(path, "r", encoding="utf-8") as datafile:
            text = datafile.read()
    except OSError as exc:
        raise ConfigError(f"读取配置文件失败：{path}：{exc}") from exc
    try:
        data = json.loads(text)
    except json.JSONDecodeError as exc:
        raise ConfigError(
            f"{path}：JSON 语法错误（第 {exc.lineno} 行第 {exc.colno} 列）：{exc.msg}"
        ) from exc
    if not isinstance(data, dict):
        raise ConfigError(f"{path}：顶层必须是 JSON 对象")
    unknown = sorted(set(data) - TOP_LEVEL_KEYS)
    if unknown:
        raise ConfigError(f"{path}：存在未知字段：{'、'.join(unknown)}")
    for key in ("api_key", "base_url", "model"):
        if key in data and not isinstance(data[key], str):
            raise ConfigError(f"{path}：字段 {key} 必须是字符串")
    if "prompts" in data:
        prompts = data["prompts"]
        if not isinstance(prompts, dict):
            raise ConfigError(f"{path}：字段 prompts 必须是对象")
        unknown_prompts = sorted(set(prompts) - set(PROMPT_KEYS))
        if unknown_prompts:
            raise ConfigError(
                f"{path}：prompts 存在未知字段：{'、'.join(unknown_prompts)}")
        for key, value in prompts.items():
            if not isinstance(value, str):
                raise ConfigError(f"{path}：prompts.{key} 必须是字符串")
    if "story_names" in data:
        names = data["story_names"]
        if not isinstance(names, list) or not all(
                isinstance(name, str) and name.strip() for name in names):
            raise ConfigError(
                f"{path}：字段 story_names 必须是非空字符串数组")
    return data


def _normalize_base_url(value: str, label: str) -> str:
    """校验 base_url 为 http/https 地址并规范化为末尾带一个 / 的形式。

        Args:
            value: 待校验的 base_url 字符串。
            label: 错误信息中显示的配置来源标签。

        Returns:
            末尾带一个斜杠的规范化地址；地址非法时抛 ConfigError。
    """
    text = value.strip()
    if not text:
        raise ConfigError(f"{label}：字段 base_url 不能为空白字符串")
    if any(ch.isspace() for ch in text):
        raise ConfigError(f"{label}：字段 base_url 不能包含空白字符")
    parts = urlsplit(text)
    if parts.scheme.lower() not in {"http", "https"} or not parts.netloc:
        # noinspection HttpUrlsUsage
        raise ConfigError(
            f"{label}：字段 base_url 必须是 http:// 或 https:// 开头的有效地址")
    if parts.query or parts.fragment:
        raise ConfigError(f"{label}：字段 base_url 不能包含查询参数或片段")
    path = parts.path or "/"
    if not path.endswith("/"):
        path += "/"
    return f"{parts.scheme.lower()}://{parts.netloc}{path}"


def _load_prompt_file(label: str, key: str, raw_path: str) -> str:
    """读取 prompts.<key> 指向的提示词文件并返回正文。

        路径必须是 .md 或 .txt 的绝对路径；按 UTF-8 读取（兼容 BOM），换行统一为 LF。

        Args:
            label: 错误信息中显示的配置来源标签。
            key: 提示词名称，用于指出出错的字段。
            raw_path: 配置中填写的提示词文件路径。

        Returns:
            提示词文件正文；路径非法、后缀不符、文件不可读或内容为空时抛 ConfigError。
    """
    path = raw_path.strip()
    if not os.path.isabs(path):
        raise ConfigError(
            f"{label}：prompts.{key} 必须填写提示词文件的绝对路径"
            f"（.md 或 .txt）：{path}")
    suffix = os.path.splitext(path)[1].lower()
    if suffix not in _PROMPT_FILE_SUFFIXES:
        raise ConfigError(
            f"{label}：prompts.{key} 只支持 .md 或 .txt 文件：{path}")
    if not os.path.isfile(path):
        raise ConfigError(
            f"{label}：prompts.{key} 指向的提示词文件不存在或不是文件：{path}")
    try:
        with open(path, "r", encoding="utf-8-sig") as prompt_file:
            text = prompt_file.read()
    except (OSError, UnicodeDecodeError) as exc:
        raise ConfigError(f"{label}：读取提示词文件失败：{path}：{exc}") from exc
    if not text.strip():
        raise ConfigError(
            f"{label}：prompts.{key} 指向的提示词文件内容为空：{path}")
    return text


def resolve_settings(path: str | None, raw: dict[str, Any]) -> Settings:
    """把原始配置字典合并环境变量与内置值，得到生效配置。

        prompts 中非空的值按提示词文件绝对路径读入正文，空串或纯空白表示不覆盖该项。

        Args:
            path: 命中的配置文件路径，未命中时为 None。
            raw: 原始配置字段字典。

        Returns:
            合并后的生效 Settings；字段非法或提示词文件不可用时抛 ConfigError。
    """
    label = path or CONFIG_FILENAME
    api_key = raw.get("api_key", "")
    if api_key == "":
        api_key = os.getenv(API_KEY_ENV) or ""
    base_value = raw.get("base_url", "")
    base_url = (DEFAULT_BASE_URL if base_value == ""
                else _normalize_base_url(base_value, label))
    model_value = raw.get("model", "")
    if model_value == "":
        model = DEFAULT_MODEL
    else:
        model = model_value.strip()
        if not model:
            raise ConfigError(f"{label}：字段 model 不能为空白字符串")
        if any(ch.isspace() for ch in model):
            raise ConfigError(f"{label}：字段 model 不能包含空白字符")
    raw_prompts = raw.get("prompts", {})
    overrides: dict[str, str] = {}
    for key, value in raw_prompts.items():
        if value.strip():
            overrides[key] = _load_prompt_file(label, key, value)
    seen: set[str] = set()
    story_names: list[str] = []
    for name in raw.get("story_names") or []:
        cleaned = name.strip()
        if cleaned and cleaned not in seen:
            seen.add(cleaned)
            story_names.append(cleaned)
    return Settings(path=path, api_key=api_key, base_url=base_url,
                    model=model, prompts=overrides,
                    story_names=tuple(story_names))


def build_template() -> dict[str, Any]:
    """返回配置文件模板：base_url 与 model 填内置值，其余字段为空字符串或空数组。

        Returns:
            含默认 base_url、model 与空 api_key、prompts、story_names 的模板字典。
    """
    return {
        "api_key": "",
        "base_url": DEFAULT_BASE_URL,
        "model": DEFAULT_MODEL,
        "prompts": {key: "" for key in PROMPT_KEYS},
        "story_names": [],
    }


def create_template(workspace_root: str) -> tuple[str, str | None]:
    """在工作目录根写入模板，返回 (模板路径, 上层已有配置路径或 None)。

        工作目录根已有 geh_settings.json 时抛 ConfigError，不覆盖。上层存在配置时
        仍写入模板，第二个返回值提供上层路径供调用方提示模板会优先生效。

        Args:
            workspace_root: 工作目录路径。

        Returns:
            (生成的模板路径, 上层已有配置路径或 None)；已有配置时抛 ConfigError。
    """
    root = os.path.abspath(workspace_root)
    target = os.path.join(root, CONFIG_FILENAME)
    if os.path.exists(target):
        raise ConfigError(f"配置文件已存在，拒绝覆盖：{target}")
    parent = os.path.dirname(root)
    upper = discover_config(parent) if parent != root else None
    try:
        with open(target, "w", encoding="utf-8", newline="\n") as datafile:
            json.dump(build_template(), datafile, ensure_ascii=False, indent=4)
            datafile.write("\n")
    except OSError as exc:
        raise ConfigError(f"写入配置文件模板失败：{target}：{exc}") from exc
    _LOGGER.info("已生成配置文件模板：%s", target)
    return target, upper


def check_api_key(base_url: str, api_key: str) -> KeyCheckResult:
    """请求 <base_url>models 校验 Key；区分缺失、无效、余额不足、服务与网络异常。

        Args:
            base_url: 模型服务的 base_url，末尾带斜杠。
            api_key: 待校验的 API Key。

        Returns:
            描述校验结论的 KeyCheckResult，kind 取 ok / missing / invalid /
            insufficient / http_error / network。
    """
    if not api_key or not api_key.strip():
        return KeyCheckResult(
            "missing",
            "未配置 API Key：配置文件 api_key 为空且环境变量 "
            f"{API_KEY_ENV} 未设置")
    if any(ch.isspace() for ch in api_key):
        return KeyCheckResult("invalid", "API Key 包含空白字符，请重新复制完整 Key")
    with elapsed("API Key 校验"):
        return _request_api_key(base_url, api_key)


def _request_api_key(base_url: str, api_key: str) -> KeyCheckResult:
    """请求 <base_url>models 校验 Key 的有效性并归类 HTTP 与网络错误。

        Args:
            base_url: 模型服务的 base_url，末尾带斜杠。
            api_key: 已通过本地格式检查的非空 API Key。

        Returns:
            描述校验结论的 KeyCheckResult，kind 取 ok / invalid / insufficient /
            http_error / network。
    """
    url = f"{base_url}models"
    request = urllib.request.Request(
        url,
        headers={"Authorization": f"Bearer {api_key}",
                 "Accept": "application/json"},
        method="GET",
    )
    try:
        with urllib.request.urlopen(request, timeout=API_KEY_TIMEOUT) as response:
            status = response.status
    except urllib.error.HTTPError as exc:
        if exc.code in {401, 403}:
            return KeyCheckResult(
                "invalid",
                f"API Key 无效或无权限（HTTP {exc.code}），"
                "请检查是否复制完整或已被删除")
        if exc.code == 402:
            return KeyCheckResult(
                "insufficient", "API Key 对应账户余额不足（HTTP 402）")
        return KeyCheckResult("http_error", f"校验 API Key 失败（HTTP {exc.code}）")
    except urllib.error.URLError as exc:
        return KeyCheckResult(
            "network", f"无法连接模型服务校验 API Key（{exc.reason}）")
    except OSError as exc:
        return KeyCheckResult(
            "network", f"无法连接模型服务校验 API Key（{exc}）")
    if status != 200:
        return KeyCheckResult("http_error", f"校验 API Key 失败（HTTP {status}）")
    return KeyCheckResult("ok", "API Key 有效")


def check_workspace_config(workspace_root: str) -> ConfigCheckResult:
    """查找配置并校验 Key；无配置且 Key 缺失/无效时在工作目录根自动创建模板。

        自动创建只发生在扫描不到任何配置文件、且失败类型为 missing 或 invalid 时。
        已有配置不修改；其他失败类型（余额不足/服务异常/网络不可用/解析错误）不创建。

        Args:
            workspace_root: 工作目录路径。

        Returns:
            描述配置与 Key 校验结果的 ConfigCheckResult；校验通过时 settings 非 None。
    """
    path = discover_config(workspace_root)
    if path is not None:
        _LOGGER.debug("命中配置文件：%s", path)
        try:
            raw = load_config(path)
            settings = resolve_settings(path, raw)
        except ConfigError as exc:
            _LOGGER.warning("配置文件校验失败：%s：%s", path, exc, exc_info=True)
            return ConfigCheckResult(False, None, str(exc), path, None)
        result = check_api_key(settings.base_url, settings.api_key)
        if result.ok:
            _LOGGER.info("配置校验通过：配置文件=%s base_url=%s model=%s",
                         path, settings.base_url, settings.model)
            return ConfigCheckResult(True, settings, "", path, None)
        _LOGGER.warning("配置校验未通过：配置文件=%s 原因=%s", path, result.message)
        return ConfigCheckResult(False, None, result.message, path, None)

    _LOGGER.debug("未找到 %s，使用内置配置与环境变量", CONFIG_FILENAME)
    try:
        settings = resolve_settings(None, {})
    except ConfigError as exc:
        _LOGGER.warning("内置配置解析失败：%s", exc, exc_info=True)
        return ConfigCheckResult(False, None, str(exc), None, None)
    result = check_api_key(settings.base_url, settings.api_key)
    if result.ok:
        _LOGGER.info("配置校验通过：使用环境变量/内置配置 base_url=%s model=%s",
                     settings.base_url, settings.model)
        return ConfigCheckResult(True, settings, "", None, None)
    if result.kind in {"missing", "invalid"}:
        try:
            created, _ = create_template(workspace_root)
        except ConfigError as exc:
            _LOGGER.warning("配置校验未通过且自动创建模板失败：%s：%s",
                            result.message, exc, exc_info=True)
            return ConfigCheckResult(
                False, None, f"{result.message}；自动创建模板失败：{exc}", None, None)
        _LOGGER.warning("配置校验未通过：%s；已自动生成模板：%s",
                        result.message, created)
        return ConfigCheckResult(False, None, result.message, created, created)
    _LOGGER.warning("配置校验未通过：%s", result.message)
    return ConfigCheckResult(False, None, result.message, None, None)


def guide_text(result: ConfigCheckResult) -> str:
    """生成与校验结果配套的中文修改引导。

        Args:
            result: 工作目录配置校验结果。

        Returns:
            提示修改配置文件、设置环境变量或检查网络的中文引导文本。
    """
    lines: list[str] = []
    if result.created_template:
        lines.append(f"已在工作目录生成配置文件模板：{result.created_template}")
        lines.append("模板已填入 base_url 与 model；api_key 为空字符串，"
                     "prompts 各键为空表示使用内置提示词，填写 .md / .txt 绝对路径可替换。")
    elif result.config_path:
        lines.append(f"当前配置文件：{result.config_path}")
    if result.created_template or result.config_path:
        lines.append(
            "请修改配置文件中的 api_key，或设置环境变量 "
            f"{API_KEY_ENV}，然后重新校验。")
    else:
        lines.append(
            "请检查网络连接后重试；也可以在工作目录放置 "
            f"{CONFIG_FILENAME} 或设置环境变量 {API_KEY_ENV}。")
    return "\n".join(lines)
