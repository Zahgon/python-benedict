from collections.abc import Callable, MutableMapping
from typing import TypeVar, cast

from benedict.core.clone import clone
from benedict.utils import type_util

_K = TypeVar("_K")
_V = TypeVar("_V")


def _filter_deep(
    d: MutableMapping[_K, _V], predicate: Callable[[_K, _V], bool]
) -> MutableMapping[_K, _V]:
    pass


def filter(
    d: MutableMapping[_K, _V],
    predicate: Callable[[_K, _V], bool],
    deep: bool = False,
) -> MutableMapping[_K, _V]:
    pass
