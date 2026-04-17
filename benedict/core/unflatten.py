from __future__ import annotations

from collections.abc import MutableMapping
from typing import Any

from benedict.core.clone import clone
from benedict.dicts.keylist import keylist_util
from benedict.utils import type_util


def _unflatten_item(key: str, value: Any, separator: str) -> tuple[list[Any], Any]:
    pass


def unflatten(d: MutableMapping[Any, Any], separator: str = "_") -> Any:
    pass
