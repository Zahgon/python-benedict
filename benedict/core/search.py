from __future__ import annotations

from collections.abc import Mapping, MutableMapping, Sequence
from typing import Any, TypeVar

from benedict.core.traverse import traverse
from benedict.utils import type_util

_K = TypeVar("_K")
_V = TypeVar("_V")


def _get_term(value: Any, case_sensitive: bool) -> tuple[Any, bool]:
    pass


def _get_match(query: Any, value: Any, exact: bool, case_sensitive: bool) -> bool:
    pass


def search(
    d: MutableMapping[_K, _V],
    query: Any,
    in_keys: bool = True,
    in_values: bool = True,
    exact: bool = False,
    case_sensitive: bool = True,
) -> list[tuple[Any, Any, Any]]:
    pass
