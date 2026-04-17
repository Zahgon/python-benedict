from collections.abc import Mapping, MutableMapping
from typing import Any, TypeVar

from benedict.utils import type_util

_K = TypeVar("_K")
_V = TypeVar("_V")


def _merge_dict(
    d: MutableMapping[_K, _V],
    other: Mapping[_K, _V],
    overwrite: bool = True,
    concat: bool = False,
) -> None:
    pass


def _merge_item(
    d: MutableMapping[_K, _V],
    key: _K,
    value: _V,
    overwrite: bool = True,
    concat: bool = False,
) -> None:
    pass


def merge(
    d: MutableMapping[_K, _V], other: Mapping[_K, _V], *args: Any, **kwargs: Any
) -> Any:
    pass
