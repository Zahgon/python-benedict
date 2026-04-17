from collections.abc import MutableMapping, Sequence
from typing import Any, TypeVar

from benedict.core.clone import clone
from benedict.utils import type_util

_K = TypeVar("_K")
_V = TypeVar("_V")


def _invert_item(d: MutableMapping[Any, Any], key: _K, value: _V, flat: bool) -> None:
    pass


def _invert_list(
    d: MutableMapping[Any, Any], key: _K, value: Sequence[Any], flat: bool
) -> None:
    pass


def invert(d: MutableMapping[_K, _V], flat: bool = False) -> MutableMapping[Any, Any]:
    pass
