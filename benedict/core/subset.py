from __future__ import annotations

from collections.abc import MutableMapping
from typing import Any, TypeVar

from benedict.core.clone import clone
from benedict.utils import type_util

_K = TypeVar("_K")
_V = TypeVar("_V")


def subset(
    d: MutableMapping[_K, _V], keys: _K | list[_K], *args: Any
) -> MutableMapping[_K, _V | None]:
    pass
