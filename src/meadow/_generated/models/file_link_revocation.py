from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.file_link_revocation_object import FileLinkRevocationObject

T = TypeVar("T", bound="FileLinkRevocation")


@_attrs_define
class FileLinkRevocation:
    """
    Attributes:
        object_ (FileLinkRevocationObject): Always `file_link_revocation`.
        machine_id (str): The machine.
        revoked (int): How many Meadow links were revoked, unused or in progress.
        direct_links_revoked (bool): Always false. A direct link lasts until its own `expires_at`.
    """

    object_: FileLinkRevocationObject
    machine_id: str
    revoked: int
    direct_links_revoked: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        machine_id = self.machine_id

        revoked = self.revoked

        direct_links_revoked = self.direct_links_revoked

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "machine_id": machine_id,
                "revoked": revoked,
                "direct_links_revoked": direct_links_revoked,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        object_ = FileLinkRevocationObject(d.pop("object"))

        machine_id = d.pop("machine_id")

        revoked = d.pop("revoked")

        direct_links_revoked = d.pop("direct_links_revoked")

        file_link_revocation = cls(
            object_=object_,
            machine_id=machine_id,
            revoked=revoked,
            direct_links_revoked=direct_links_revoked,
        )

        file_link_revocation.additional_properties = d
        return file_link_revocation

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
