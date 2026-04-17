from __future__ import annotations

import re
from typing import Any, TypeAlias

from benedict.core import traverse
from benedict.utils import type_util

KEY_INDEX_RE = r"(?:\[[\'\"]*(\-?[\d]+)[\'\"]*\]){1}$"
KeyType: TypeAlias = list[str | int] | tuple[str | int, ...] | int | str | None


def check_keys(d: Any, separator: str | None) -> None:
    """
    Check if dict keys contain keypath separator.
    """
    pass


def parse_keys(keypath: KeyType, separator: str | None) -> list[str | int]:
    """
    Parse keys from keylist or keypath using the given separator.
    """
    pass


def _split_key_indexes(key: str) -> list[str | int]:
    """
    Splits key indexes:
    eg. 'item[0][1]' -> ['item', 0, 1].
    """
    pass


def _split_keys(keypath: str, separator: str | None) -> list[str]:
    """
    Splits keys using the given separator:
    eg. 'item.subitem[1]' -> ['item', 'subitem[1]'].
    """
    pass


def _split_keys_and_indexes(keypath: Any, separator: str | None) -> list[Any]:
    """
    Splits keys and indexes using the given separator:
    eg. 'item[0].subitem[1]' -> ['item', 0, 'subitem', 1].
    """
    pass
