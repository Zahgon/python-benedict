from __future__ import annotations

from collections.abc import Callable
from configparser import DEFAULTSECT as default_section
from configparser import RawConfigParser
from io import StringIO
from json.decoder import JSONDecodeError
from typing import Any

from benedict.serializers.abstract import AbstractSerializer
from benedict.serializers.json import JSONSerializer
from benedict.utils import type_util


class INISerializer(AbstractSerializer[str, dict[str, Any]]):
    """
    This class describes an ini serializer.
    """

    def __init__(self) -> None:
        super().__init__(
            extensions=[
                "ini",
            ],
        )
        self._json = JSONSerializer()

    @staticmethod
    def _get_parser(options: dict[str, Any]) -> RawConfigParser:
        pass

    @staticmethod
    def _get_section_option_value(
        parser: RawConfigParser, section: str, option: str
    ) -> str | int | float | bool | None:
        pass

    def decode(self, s: str, **kwargs: Any) -> dict[str, Any]:
        pass

    def encode(self, d: dict[str, Any], **kwargs: Any) -> str:
        pass
