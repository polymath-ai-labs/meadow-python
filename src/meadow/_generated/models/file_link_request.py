from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.file_link_request_operation import FileLinkRequestOperation
from ..types import UNSET, Unset

T = TypeVar("T", bound="FileLinkRequest")


@_attrs_define
class FileLinkRequest:
    """
    Attributes:
        path (str): Absolute path of the file, at most 4096 bytes, with no `..` segment. Not a directory.
        operation (FileLinkRequestOperation): `read` downloads the file with `GET`; `write` creates or replaces it with
            `PUT`.
        max_bytes (int | Unset): The most bytes the link moves, either way. 104857600 (100 MiB) when left out. A larger
            file or body is refused with 413.
        ttl_seconds (int | Unset): How long an unused link works, in seconds. Meadow shortens it to the sandbox's
            remaining lifetime, and a direct link to 300. Default: 300.
        direct (bool | Unset): Ask for the provider's own link. 403 unless the project's `allow_direct_signed_file_urls`
            is true. Default: False.
    """

    path: str
    operation: FileLinkRequestOperation
    max_bytes: int | Unset = UNSET
    ttl_seconds: int | Unset = 300
    direct: bool | Unset = False

    def to_dict(self) -> dict[str, Any]:
        path = self.path

        operation = self.operation.value

        max_bytes = self.max_bytes

        ttl_seconds = self.ttl_seconds

        direct = self.direct

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "path": path,
                "operation": operation,
            }
        )
        if max_bytes is not UNSET:
            field_dict["max_bytes"] = max_bytes
        if ttl_seconds is not UNSET:
            field_dict["ttl_seconds"] = ttl_seconds
        if direct is not UNSET:
            field_dict["direct"] = direct

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        path = d.pop("path")

        operation = FileLinkRequestOperation(d.pop("operation"))

        max_bytes = d.pop("max_bytes", UNSET)

        ttl_seconds = d.pop("ttl_seconds", UNSET)

        direct = d.pop("direct", UNSET)

        file_link_request = cls(
            path=path,
            operation=operation,
            max_bytes=max_bytes,
            ttl_seconds=ttl_seconds,
            direct=direct,
        )

        return file_link_request
