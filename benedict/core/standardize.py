import re
from collections.abc import MutableMapping
from typing import Any

from slugify import slugify

from benedict.core.rename import rename
from benedict.core.traverse import traverse
from benedict.utils import type_util


def _standardize_item(d: MutableMapping[Any, Any], key: Any, value: Any) -> None:
    pass


def standardize(d: MutableMapping[Any, Any]) -> None:
    pass
