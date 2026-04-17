from __future__ import annotations

from collections.abc import Mapping, MutableSequence, Sequence
from typing import Any, TypeVar

from benedict.utils import type_util

_K = TypeVar("_K")
_V = TypeVar("_V", bound=MutableSequence[Any])


def groupby(items: Sequence[Mapping[_K, Any]], key: _K) -> dict[Any, Any]:
    pass
