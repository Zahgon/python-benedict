from __future__ import annotations

import fsutil

try:
    from openpyxl import load_workbook
    from xlrd import open_workbook

    xls_installed = True
except ModuleNotFoundError:
    xls_installed = False

from collections.abc import Sequence
from typing import Any, NoReturn

from slugify import slugify

from benedict.extras import require_xls
from benedict.serializers.abstract import AbstractSerializer


class XLSSerializer(AbstractSerializer[str, list[dict[str, Any]]]):
    """
    This class describes a xls serializer.
    """

    def __init__(self) -> None:
        super().__init__(
            extensions=[
                "xls",
                "xlsx",
                "xlsm",
            ],
        )

    def _get_sheet_index_and_name_from_options(self, **kwargs: Any) -> tuple[int, str]:
        pass

    def _get_sheet_index_by_name(
        self, sheet_name: str, sheet_names: Sequence[str]
    ) -> int:
        pass

    def _get_sheet_columns_indexes(self, columns_count: int) -> list[int]:
        pass

    def _decode_legacy(self, s: str, **kwargs: Any) -> list[dict[str, Any]]:
        pass

    def _decode(self, s: str, **kwargs: Any) -> list[dict[str, Any]]:
        pass

    def decode(self, s: str, **kwargs: Any) -> list[dict[str, Any]]:
        pass

    def encode(self, d: list[dict[str, Any]], **kwargs: Any) -> NoReturn:
        # require_xls(installed=xls_installed)
        raise NotImplementedError
