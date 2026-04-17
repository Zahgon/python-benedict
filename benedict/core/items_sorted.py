from __future__ import annotations

from collections.abc import Mapping

from useful_types import SupportsRichComparisonT


def _items_sorted_by_item_at_index(
    d: Mapping[SupportsRichComparisonT, SupportsRichComparisonT],
    index: int,
    reverse: bool,
) -> list[tuple[SupportsRichComparisonT, SupportsRichComparisonT]]:
    pass


def items_sorted_by_keys(
    d: Mapping[SupportsRichComparisonT, SupportsRichComparisonT], reverse: bool = False
) -> list[tuple[SupportsRichComparisonT, SupportsRichComparisonT]]:
    pass


def items_sorted_by_values(
    d: Mapping[SupportsRichComparisonT, SupportsRichComparisonT], reverse: bool = False
) -> list[tuple[SupportsRichComparisonT, SupportsRichComparisonT]]:
    pass
