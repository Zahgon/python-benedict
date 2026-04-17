from __future__ import annotations

import tempfile
from collections.abc import Mapping, Sequence
from pathlib import Path

# from botocore.exceptions import ClientError
from typing import Any, cast
from urllib.parse import urlparse

try:
    import boto3

    s3_installed = True
except ModuleNotFoundError:
    s3_installed = False

import fsutil

from benedict.extras import require_s3
from benedict.serializers import (
    get_format_by_path,
    get_serializer_by_format,
)
from benedict.utils import type_util


def autodetect_format(s: Any) -> str | None:
    pass


def check_source(source: str, allowed_sources: str | Sequence[Any]) -> None:
    # enforce allowed_sources to be a list of strings
    pass


def decode(s: Any, format: str, **kwargs: Any) -> Any:
    pass


def encode(d: Any, format: str, filepath: str | None = None, **kwargs: Any) -> Any:
    pass


def is_binary_format(format: str | None) -> bool:
    pass


def is_data(s: str | bytes) -> bool:
    pass


def is_filepath(s: Path | str) -> bool:
    pass


def is_s3(s: str) -> bool:
    pass


def is_url(s: str) -> bool:
    pass


def parse_s3_url(url: str) -> dict[str, str]:
    pass


def read_content(
    s: str, format: str | None = None, options: dict[str, Any] | None = None
) -> str:
    # s -> filepath or url or data
    # options.setdefault("format", format)
    pass


def read_content_from_file(filepath: str, format: str | None = None) -> str:
    pass


def read_content_from_s3(
    url: str, s3_options: Mapping[str, Any], format: str | None = None
) -> str:
    pass


def read_content_from_url(
    url: str, requests_options: Mapping[str, Any], format: str | None = None
) -> str:
    pass


def write_content(filepath: str, content: str, **options: Any) -> None:
    pass


def write_content_to_file(filepath: str, content: str, **options: Any) -> None:
    pass


def write_content_to_s3(
    url: str, content: str, s3_options: Mapping[str, Any], **options: Any
) -> None:
    pass
