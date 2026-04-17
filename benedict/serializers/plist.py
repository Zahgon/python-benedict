import plistlib
from typing import Any

from benedict.serializers.abstract import AbstractSerializer


class PListSerializer(AbstractSerializer[Any, str]):
    """
    This class describes a p list serializer.
    https://docs.python.org/3/library/plistlib.html
    """

    def __init__(self) -> None:
        super().__init__(
            extensions=[
                "plist",
            ],
        )

    def decode(self, s: str, **kwargs: Any) -> Any:
        pass

    def encode(self, d: Any, **kwargs: Any) -> str:
        pass
