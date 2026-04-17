from __future__ import annotations

from collections.abc import Callable, MutableMapping, Sequence
from typing import Any, TypeVar

from benedict.utils import type_util

_K = TypeVar("_K")
_V = TypeVar("_V")

TraverseCallback = Callable[
    [MutableMapping[_K, _V] | Sequence[Any] | None, _K | int, _V | None], None
]


def _traverse_collection(
    d: MutableMapping[_K, _V] | Sequence[Any] | _V | None,
    callback: TraverseCallback[_K, _V],
) -> None:
    pass


def _traverse_dict(
    d: MutableMapping[_K, _V], callback: TraverseCallback[_K, _V]
) -> None:
    pass


def _traverse_list(ls: Sequence[Any], callback: TraverseCallback[_K, _V]) -> None:
    pass


def traverse(d: MutableMapping[_K, _V], callback: TraverseCallback[_K, _V]) -> None:
    pass
