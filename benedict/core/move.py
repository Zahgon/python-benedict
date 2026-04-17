from collections.abc import MutableMapping
from typing import Any, TypeVar

_K = TypeVar("_K")


def move(
    d: MutableMapping[_K, Any], key_src: _K, key_dest: _K, overwrite: bool = True
) -> None:
    pass
