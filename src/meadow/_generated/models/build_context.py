from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="BuildContext")


@_attrs_define
class BuildContext:
    """
    Attributes:
        id (str): Pass as `build_context_id` on `POST /v1/images`.
        sha256 (str): Hash of the uploaded bytes.
        size_bytes (int): Size of the uploaded archive in bytes.
        expires_at (datetime.datetime): When the context is removed, 24 hours after its last use.
    """

    id: str
    sha256: str
    size_bytes: int
    expires_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        sha256 = self.sha256

        size_bytes = self.size_bytes

        expires_at = self.expires_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "sha256": sha256,
                "size_bytes": size_bytes,
                "expires_at": expires_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        sha256 = d.pop("sha256")

        size_bytes = d.pop("size_bytes")

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        build_context = cls(
            id=id,
            sha256=sha256,
            size_bytes=size_bytes,
            expires_at=expires_at,
        )

        build_context.additional_properties = d
        return build_context

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
