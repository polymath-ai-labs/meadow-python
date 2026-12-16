from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.byoc_hardware import BYOCHardware


T = TypeVar("T", bound="BYOCReview")


@_attrs_define
class BYOCReview:
    """
    Attributes:
        id (str):
        node_name (str):
        key_fingerprint (str):
        detected (BYOCHardware): Hardware reported at attachment before the owner's routing limits.
        tags (list[str]):
        expires_at (datetime.datetime):
        available_until (datetime.datetime | Unset):
    """

    id: str
    node_name: str
    key_fingerprint: str
    detected: BYOCHardware
    tags: list[str]
    expires_at: datetime.datetime
    available_until: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        node_name = self.node_name

        key_fingerprint = self.key_fingerprint

        detected = self.detected.to_dict()

        tags = self.tags

        expires_at = self.expires_at.isoformat()

        available_until: str | Unset = UNSET
        if not isinstance(self.available_until, Unset):
            available_until = self.available_until.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "node_name": node_name,
                "key_fingerprint": key_fingerprint,
                "detected": detected,
                "tags": tags,
                "expires_at": expires_at,
            }
        )
        if available_until is not UNSET:
            field_dict["available_until"] = available_until

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.byoc_hardware import BYOCHardware  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        node_name = d.pop("node_name")

        key_fingerprint = d.pop("key_fingerprint")

        detected = BYOCHardware.from_dict(d.pop("detected"))

        tags = cast(list[str], d.pop("tags"))

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        _available_until = d.pop("available_until", UNSET)
        available_until: datetime.datetime | Unset
        if isinstance(_available_until, Unset):
            available_until = UNSET
        else:
            available_until = datetime.datetime.fromisoformat(_available_until)

        byoc_review = cls(
            id=id,
            node_name=node_name,
            key_fingerprint=key_fingerprint,
            detected=detected,
            tags=tags,
            expires_at=expires_at,
            available_until=available_until,
        )

        byoc_review.additional_properties = d
        return byoc_review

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
