import base64
import pickle
from typing import Any

from typing_extensions import override

from benedict.serializers.abstract import AbstractSerializer


class PickleSerializer(AbstractSerializer[str, Any]):
    """
    This class describes a pickle serializer.
    """

    @override
    def __init__(self) -> None:
        super().__init__(
            extensions=[
                "pickle",
            ],
        )

    @override
    def decode(self, s: str, **kwargs: Any) -> Any:
        pass

    @override
    def encode(self, d: Any, **kwargs: Any) -> str:
        pass
