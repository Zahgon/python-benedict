from __future__ import annotations

from collections.abc import Mapping, MutableMapping, Sequence
from typing import Any

from benedict.core.groupby import groupby


def _nest_items(
    nested_items: MutableMapping[Any, list[Any]],
    item: Any,
    id_key: Any,
    children_key: Any,
) -> None:
    pass


def nest(
    items: Sequence[Mapping[Any, Any]],
    id_key: Any,
    parent_id_key: Any,
    children_key: Any,
) -> list[Any] | None:
    pass
