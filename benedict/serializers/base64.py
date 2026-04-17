from __future__ import annotations

import base64
from collections.abc import MutableMapping
from typing import Any, cast
from urllib.parse import unquote

from benedict.serializers.abstract import AbstractSerializer
from benedict.utils import type_util


class Base64CoreSerializer(AbstractSerializer[str, str | bytes]):
    """
    This class describes a base64 core serializer.
    """

    def __init__(self) -> None:
        super().__init__(
            extensions=[
                "b64",
                "base64",
            ],
        )

    def _fix_url_encoding_and_padding(self, s: str) -> str:
        # fix urlencoded chars
        pass

    def decode(self, s: str, **kwargs: Any) -> str | bytes:
        pass

    def encode(self, d: str | bytes, **kwargs: Any) -> str:
        pass


class Base64Serializer(Base64CoreSerializer):
    def __init__(self) -> None:
        super().__init__()

    def _pop_options(
        self, options: MutableMapping[str, Any]
    ) -> tuple[AbstractSerializer[Any, Any] | None, Any]:
        pass

    def decode(self, s: str, **kwargs: Any) -> str | bytes:
        pass

    def encode(self, d: str | bytes, **kwargs: Any) -> str:
        pass
