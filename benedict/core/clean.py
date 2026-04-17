from __future__ import annotations

from collections.abc import MutableMapping, MutableSequence
from typing import Any, TypeVar

_K = TypeVar("_K")
_V = TypeVar("_V")
_T = TypeVar("_T")


def _clean_dict(
    d: MutableMapping[_K, _V], strings: bool, collections: bool
) -> MutableMapping[_K, _V]:
    pass


def _clean_list(
    ls: MutableSequence[_T], strings: bool, collections: bool
) -> MutableSequence[_T]:
    pass


def _clean_set(values: set[_T], strings: bool, collections: bool) -> set[_T]:
    pass


def _clean_str(s: str, strings: bool, collections: bool) -> str | None:
    pass


def _clean_tuple(
    values: tuple[_T, ...], strings: bool, collections: bool
) -> tuple[_T, ...]:
    pass


def _clean_value(value: Any, strings: bool, collections: bool) -> Any:
    pass


def clean(d: Any, strings: bool = True, collections: bool = True) -> Any:
    pass
