from benedict.exceptions import ExtrasRequireModuleNotFoundError

__all__ = [
    "require_html",
    "require_parse",
    "require_s3",
    "require_toml",
    "require_xls",
    "require_xml",
    "require_yaml",
]


def _require_optional_dependencies(*, target: str, installed: bool) -> None:
    pass


def require_html(*, installed: bool) -> None:
    pass


def require_parse(*, installed: bool) -> None:
    pass


def require_s3(*, installed: bool) -> None:
    pass


def require_toml(*, installed: bool) -> None:
    pass


def require_xls(*, installed: bool) -> None:
    pass


def require_xml(*, installed: bool) -> None:
    pass


def require_yaml(*, installed: bool) -> None:
    pass
