from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from benedict.core.keylists import keylists
from benedict.utils import type_util


def keypaths(
    d: Mapping[Any, Any],
    separator: str | None = ".",
    indexes: bool = False,
    sort: bool = True,
) -> list[str]:
    pass
