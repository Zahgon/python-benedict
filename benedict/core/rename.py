from collections.abc import MutableMapping
from typing import Any, TypeVar

from benedict.core.move import move
from benedict.utils import type_util

_K = TypeVar("_K")


def _rename_deep(d: MutableMapping[_K, Any], key: _K, key_new: _K) -> None:
    pass


def rename(
    d: MutableMapping[_K, Any], key: _K, key_new: _K, deep: bool = False
) -> None:
    pass
