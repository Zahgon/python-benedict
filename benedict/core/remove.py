from __future__ import annotations

from collections.abc import MutableMapping
from typing import Any

from benedict.utils import type_util


def _remove_deep(d: MutableMapping[Any, Any], keys_list: list[Any]) -> None:
    pass


def remove(
    d: MutableMapping[Any, Any], keys: Any, *args: Any, deep: bool = False
) -> None:
    pass
