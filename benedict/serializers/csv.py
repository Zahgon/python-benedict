from __future__ import annotations

import csv
from io import StringIO
from typing import Any

from benedict.serializers.abstract import AbstractSerializer
from benedict.utils import type_util


class CSVSerializer(AbstractSerializer[str, list[dict[str, Any]]]):
    """
    This class describes a csv serializer.
    """

    def __init__(self) -> None:
        super().__init__(
            extensions=[
                "csv",
            ],
        )

    def decode(self, s: str, **kwargs: Any) -> list[dict[str, Any]]:
        # kwargs.setdefault('delimiter', ',')
        pass

    def encode(self, d: list[dict[str, Any]], **kwargs: Any) -> str:
        pass
