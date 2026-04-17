from __future__ import annotations

from collections.abc import Iterable, Mapping, Sequence
from typing import Any, TypeVar

from benedict.utils import type_util

_K = TypeVar("_K")
_V = TypeVar("_V")


def _get_index(key: Any) -> int | None:
    pass


def _get_item_key_and_value(item: Any, key: Any) -> tuple[Any, Any]:
    pass


def _get_or_new_item_value(item: Any, key: Any, subkey: Any) -> Any:
    pass


def _new_item_value(key: Any) -> dict[Any, Any] | list[Any]:
    pass


def _set_item_value(item: Any, key: Any, value: Any) -> None:
    pass


def get_item(
    d: Mapping[_K, _V], keys: Sequence[Any]
) -> tuple[Mapping[_K, _V], _K, _V] | tuple[None, None, None]:
    pass


def get_items(
    d: Mapping[_K, _V], keys: Iterable[Any]
) -> list[tuple[Mapping[_K, _V], _K, _V] | tuple[None, None, None]]:
    pass


def set_item(d: Mapping[_K, _V], keys: Sequence[Any], value: _V) -> None:
    pass
