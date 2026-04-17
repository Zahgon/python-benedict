from __future__ import annotations

try:
    from bs4 import BeautifulSoup

    html_installed = True
except ModuleNotFoundError:
    html_installed = False

from typing import Any, NoReturn

from benedict.extras import require_html
from benedict.serializers.abstract import AbstractSerializer
from benedict.serializers.xml import XMLSerializer


class HTMLSerializer(AbstractSerializer[str, dict[str, Any]]):
    """
    This class describes a html serializer.
    """

    def __init__(self) -> None:
        super().__init__(
            extensions=[
                "html",
            ],
        )

    def decode(self, s: str, **kwargs: Any) -> dict[str, Any]:
        pass

    def encode(self, d: dict[str, Any], **kwargs: Any) -> NoReturn:
        raise NotImplementedError
