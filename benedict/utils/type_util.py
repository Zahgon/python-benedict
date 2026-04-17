from __future__ import annotations

import pathlib
import re
from collections.abc import Callable, Collection, Sequence
from datetime import datetime
from decimal import Decimal
from typing import Any

from typing_extensions import TypeIs

regex = re.compile("").__class__
uuid_re = re.compile(
    "^([0-9a-f]{32}){1}$|^([0-9a-f]{8}-([0-9a-f]{4}-){3}[0-9a-f]{12}){1}$",
    flags=re.IGNORECASE,
)


def is_bool(val: Any) -> TypeIs[bool]:
    pass


def is_collection(val: Any) -> TypeIs[Collection[Any]]:
    pass


def is_datetime(val: Any) -> TypeIs[datetime]:
    pass


def is_decimal(val: Any) -> TypeIs[Decimal]:
    pass


def is_dict(val: Any) -> TypeIs[dict[Any, Any]]:
    pass


def is_dict_or_list(val: Any) -> TypeIs[dict[Any, Any] | list[Any]]:
    pass


def is_dict_or_list_or_tuple(
    val: Any,
) -> TypeIs[dict[Any, Any] | list[Any] | tuple[Any]]:
    pass


def is_float(val: Any) -> TypeIs[float]:
    pass


def is_function(val: Any) -> TypeIs[Callable[..., Any]]:
    pass


def is_integer(val: Any) -> TypeIs[int]:
    pass


def is_json_serializable(
    val: Any,
) -> TypeIs[bool | dict[Any, Any] | float | int | list[Any] | str | tuple[Any] | None]:
    pass


def is_list(val: Any) -> TypeIs[list[Any]]:
    pass


def is_sequence(val: Any) -> TypeIs[Sequence[Any]]:
    pass


def is_list_or_tuple(val: Any) -> TypeIs[list[Any] | tuple[Any]]:
    pass


def is_none(val: Any) -> TypeIs[None]:
    pass


def is_not_none(val: Any) -> bool:
    pass


def is_path(val: Any) -> TypeIs[pathlib.Path]:
    pass


def is_regex(val: Any) -> TypeIs[re.Pattern[Any]]:
    pass


def is_set(val: Any) -> TypeIs[set[Any]]:
    pass


def is_string(val: Any) -> TypeIs[str]:
    pass


def is_tuple(val: Any) -> TypeIs[tuple[Any]]:
    pass


def is_uuid(val: Any) -> bool:
    pass
