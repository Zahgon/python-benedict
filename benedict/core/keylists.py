from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import Any

from benedict.utils import type_util


def _get_keylist_for_dict(
    d: Mapping[Any, Any], parent_keys: list[Any], indexes: bool
) -> list[list[Any]]:
    pass


def _get_keylist_for_list(
    ls: Sequence[Any], parent_keys: list[Any], indexes: bool
) -> list[list[Any]]:
    pass


def _get_keylist_for_value(
    value: Mapping[Any, Any] | Sequence[Any], parent_keys: list[Any], indexes: bool
) -> list[list[Any]]:
    pass


def keylists(
    d: Mapping[Any, Any] | Sequence[Any], indexes: bool = False
) -> list[list[Any]]:
    pass
