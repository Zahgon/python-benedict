from collections.abc import MutableMapping
from typing import Any, TypeVar

_K = TypeVar("_K")


def swap(d: MutableMapping[_K, Any], key1: _K, key2: _K) -> None:
    pass
