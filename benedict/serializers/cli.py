from __future__ import annotations

from argparse import ArgumentError, ArgumentParser
from collections import Counter
from re import Pattern, finditer
from typing import Any, NoReturn, cast

from benedict.serializers.abstract import AbstractSerializer
from benedict.utils import type_util


class CLISerializer(AbstractSerializer[str | None, dict[str, Any]]):
    """
    This class describes a CLI serializer.
    """

    regex_keys_with_values = r"-+\w+(?=\s[^\s-])"
    """
    Regex string.
    Used to search for keys (e.g. -STRING or --STRING)
    that *aren't* followed by another key

    Example input: script.py --username example --verbose -d -e email@example.com
    - Matches: --username, -e
    - Doesn't match: script.py, example, --verbose, -d, email@example.com
    """

    regex_all_keys = r"-+\w+"
    """
    Regex string.
    Used to search for keys (e.g. -STRING or --STRING)
    no matter if they are followed by another key

    Example input: script.py --username example --verbose -d -e email@example.com
    - Matches: --username, --verbose, -d, -e
    - Doesn't match: script.py, example, email@example.com
    """

    def __init__(self) -> None:
        super().__init__(
            extensions=["cli"],
        )

    @staticmethod
    def parse_keys(regex: str | Pattern[str], string: str | None) -> list[str]:
        pass

    """Helper method, returns a list of --keys based on the regex used"""

    @staticmethod
    def _get_parser(options: dict[str, Any]) -> ArgumentParser:
        pass

    def decode(self, s: str | None = None, **kwargs: Any) -> dict[str, Any]:
        pass

    def encode(self, d: Any, **kwargs: Any) -> NoReturn:
        raise NotImplementedError
