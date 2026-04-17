from __future__ import annotations

import re
from datetime import date, datetime
from decimal import Decimal, DecimalException

try:
    import ftfy
    import phonenumbers
    from dateutil import parser as date_parser
    from MailChecker import MailChecker
    from phonenumbers import PhoneNumberFormat, phonenumberutil

    parse_installed = True
except ModuleNotFoundError:
    parse_installed = False


from collections.abc import Callable
from typing import Any, cast

from slugify import slugify
from typing_extensions import TypeIs, overload

from benedict.extras import require_parse
from benedict.serializers import JSONSerializer
from benedict.utils import type_util

CallableIsBool = Callable[[Any], TypeIs[bool]]
CallableIsDecimal = Callable[[Any], TypeIs[Decimal]]
CallableIsDict = Callable[[Any], TypeIs[dict[str, Any]]]
CallableIsListOrTuple = Callable[[Any], TypeIs[list[Any] | tuple[Any, ...]]]
CallableIsFloat = Callable[[Any], TypeIs[float]]
CallableIsInt = Callable[[Any], TypeIs[int]]
CallableIsStr = Callable[[Any], TypeIs[str]]

ParseWithTypeChecker = (
    CallableIsBool
    | CallableIsDecimal
    | CallableIsDict
    | CallableIsFloat
    | CallableIsInt
    | CallableIsListOrTuple
    | CallableIsStr
)
ParseWithParser = (
    Callable[..., bool | None]
    | Callable[..., Decimal | None]
    | Callable[..., dict[str, Any] | None]
    | Callable[..., float | None]
    | Callable[..., int | None]
    | Callable[..., list[Any] | tuple[Any, ...] | None]
    | Callable[..., str | None]
)
ParseWithInputOutput = (
    bool | Decimal | float | dict[str, Any] | list[Any] | str | tuple[Any, ...] | None
)


@overload
def _parse_with(
    val: bool | str,
    type_checker: CallableIsBool | None,
    parser: Callable[..., bool | None],
    **kwargs: Any,
) -> bool | None: ...


@overload
def _parse_with(
    val: Decimal | str,
    type_checker: CallableIsDecimal | None,
    parser: Callable[..., Decimal | None],
    **kwargs: Any,
) -> Decimal | None: ...


@overload
def _parse_with(
    val: str | dict[str, Any],
    type_checker: CallableIsDict | None,
    parser: Callable[..., dict[str, Any] | None],
    **kwargs: Any,
) -> dict[str, Any] | None: ...


@overload
def _parse_with(
    val: int | str,
    type_checker: CallableIsInt | None,
    parser: Callable[..., int | None],
    **kwargs: Any,
) -> int | None: ...


@overload
def _parse_with(
    val: float | str,
    type_checker: CallableIsFloat | None,
    parser: Callable[..., float | None],
    **kwargs: Any,
) -> float | None: ...


@overload
def _parse_with(
    val: list[Any] | tuple[Any, ...] | str,
    type_checker: CallableIsListOrTuple | None,
    parser: Callable[..., list[Any] | tuple[Any, ...] | None],
    **kwargs: Any,
) -> list[Any] | tuple[Any, ...] | None: ...


@overload
def _parse_with(
    val: str,
    type_checker: CallableIsStr | None,
    parser: Callable[..., str | None],
    **kwargs: Any,
) -> str | None: ...


def _parse_with(  # type: ignore[misc]
    val: ParseWithInputOutput,
    type_checker: ParseWithTypeChecker,
    parser: ParseWithParser,
    **kwargs: Any,
) -> ParseWithInputOutput:
    pass


def _parse_bool(val: str) -> bool | None:
    pass


def parse_bool(val: Any) -> bool | None:
    pass


def parse_date(val: str | datetime, format: str | None = None) -> date | None:
    pass


def _parse_datetime_with_format(val: str, format: str | None) -> datetime | None:
    pass


def _parse_datetime_without_format(val: str) -> datetime | None:
    pass


def _parse_datetime_from_timestamp(val: str | int | float) -> datetime | None:
    pass


def parse_datetime(val: str | datetime, format: str | None = None) -> datetime | None:
    pass


def _parse_decimal(val: str) -> Decimal | None:
    pass


def parse_decimal(val: str) -> Decimal | None:
    pass


def _parse_dict(val: str) -> dict[Any, Any] | None:
    pass


def parse_dict(val: str | dict[str, Any]) -> dict[Any, Any] | None:
    pass


def _parse_float(val: str) -> float | None:
    pass


def parse_float(val: str) -> float | None:
    pass


def _parse_email(val: str, check_blacklist: bool = True) -> str | None:
    pass


def parse_email(val: str, check_blacklist: bool = True) -> str | None:
    pass


def _parse_int(val: str) -> int | None:
    pass


def parse_int(val: int | str) -> int | None:
    pass


def _parse_list(val: str, separator: str | None = None) -> list[Any] | None:
    pass


def parse_list(
    val: str | tuple[Any, ...] | list[Any], separator: str | None = None
) -> list[Any] | None:
    pass


def _parse_phonenumber(
    val: str, country_code: str | None = None
) -> dict[str, str] | None:
    pass


def parse_phonenumber(
    val: str, country_code: str | None = None
) -> dict[str, str] | None:
    pass


def _parse_slug(val: str) -> str:
    pass


def parse_slug(val: Any) -> str:
    pass


def parse_str(val: Any) -> str:
    pass


def parse_uuid(val: str) -> str | None:
    pass
