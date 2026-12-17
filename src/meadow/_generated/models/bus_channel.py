from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.bus_channel_object import BusChannelObject

T = TypeVar("T", bound="BusChannel")


@_attrs_define
class BusChannel:
    """One project-scoped bus channel.

    Attributes:
        object_ (BusChannelObject): Always `bus_channel`.
        id (str): Channel id (`bch_...`).
        project_id (str): Project owning the channel.
        name (str): Channel slug.
        created_at (datetime.datetime): When the channel was created.
    """

    object_: BusChannelObject
    id: str
    project_id: str
    name: str
    created_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        id = self.id

        project_id = self.project_id

        name = self.name

        created_at = self.created_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "id": id,
                "project_id": project_id,
                "name": name,
                "created_at": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        object_ = BusChannelObject(d.pop("object"))

        id = d.pop("id")

        project_id = d.pop("project_id")

        name = d.pop("name")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        bus_channel = cls(
            object_=object_,
            id=id,
            project_id=project_id,
            name=name,
            created_at=created_at,
        )

        bus_channel.additional_properties = d
        return bus_channel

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
