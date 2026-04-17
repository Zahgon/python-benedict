from __future__ import annotations

from collections.abc import Sequence
from typing import Any, cast

from typing_extensions import TypeVar

from benedict.dicts.base import BaseDict
from benedict.dicts.keylist import keylist_util
from benedict.utils import type_util

_T = TypeVar("_T")
_K = TypeVar("_K", default=str)
_V = TypeVar("_V", default=Any)


class KeylistDict(BaseDict[list[str | int] | tuple[str | int, ...] | _K, _V]):
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)

    def __contains__(self, key: object) -> bool:
        if type_util.is_list(key):
            return self._contains_bystreys(key)
        return super().__contains__(key)

    def _contains_bystreys(self, keys: Sequence[_K]) -> bool:
        pass

    def __delitem__(self, key: _K | list[Any] | tuple[str | int, ...]) -> None:
        if type_util.is_list(key):
            self._delitem_bystreys(key)
            return
        super().__delitem__(key)

    def _delitem_bystreys(self, keys: Any) -> None:
        pass

    def __getitem__(self, key: list[str | int] | _K) -> _V:  # type: ignore[override]
        if type_util.is_list(key):
            return cast("_V", self._getitem_bystreys(key))
        return super().__getitem__(key)

    def _getitem_bystreys(self, keys: Any) -> Any:
        pass

    def __setitem__(
        self, key: list[str | int] | tuple[str | int, ...] | _K, value: _V
    ) -> None:
        if type_util.is_list(key):
            self._setitem_bystreys(key, value)
            return
        super().__setitem__(key, value)

    def _setitem_bystreys(self, keys: Any, value: _V) -> None:
        pass

    def get(  # type: ignore[override]
        self,
        key: list[str | int] | tuple[str | int, ...] | _K,
        default: _V | None = None,
    ) -> _V | None:
        pass

    def _get_bystreys(self, keys: Any, default: _T | _V | None = None) -> Any:
        pass

    def pop(self, key: _K | list[str], *args: Any) -> Any:  # type: ignore[override]
        pass

    def _pop_bystreys(self, keys: Sequence[Any], *args: Any) -> Any:
        pass

    def set(self, key: _K, value: _V) -> None:
        pass

    def setdefault(  # type: ignore[override]
        self,
        key: list[str | int] | tuple[str | int, ...] | _K,
        default: _V | None = None,
    ) -> _V | None:
        pass
