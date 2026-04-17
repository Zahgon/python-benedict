from __future__ import annotations

import re
from collections.abc import Mapping
from typing import Any

from benedict.core.keypaths import keypaths
from benedict.utils import type_util


def match(
    d: Mapping[Any, Any],
    pattern: str | re.Pattern[str],
    separator: str | None = ".",
    indexes: bool = True,
) -> list[Any]:
    pass
