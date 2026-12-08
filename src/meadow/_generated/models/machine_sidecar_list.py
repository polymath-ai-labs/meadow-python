from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.machine_sidecar_list_object import MachineSidecarListObject
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.machine_sidecar import MachineSidecar
    from ..models.machine_sidecar_list_relay import MachineSidecarListRelay


T = TypeVar("T", bound="MachineSidecarList")


@_attrs_define
class MachineSidecarList:
    """
    Attributes:
        object_ (MachineSidecarListObject):
        data (list[MachineSidecar]):
        relay (MachineSidecarListRelay | Unset): Left out when the machine has no `proxy_traffic_via_sidecar`.
    """

    object_: MachineSidecarListObject
    data: list[MachineSidecar]
    relay: MachineSidecarListRelay | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        data = []
        for data_item_data in self.data:
            data_item = data_item_data.to_dict()
            data.append(data_item)

        relay: dict[str, Any] | Unset = UNSET
        if not isinstance(self.relay, Unset):
            relay = self.relay.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "data": data,
            }
        )
        if relay is not UNSET:
            field_dict["relay"] = relay

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.machine_sidecar import MachineSidecar  # noqa: PLC0415
        from ..models.machine_sidecar_list_relay import MachineSidecarListRelay  # noqa: PLC0415

        d = dict(src_dict)
        object_ = MachineSidecarListObject(d.pop("object"))

        data = []
        _data = d.pop("data")
        for data_item_data in _data:
            data_item = MachineSidecar.from_dict(data_item_data)

            data.append(data_item)

        _relay = d.pop("relay", UNSET)
        relay: MachineSidecarListRelay | Unset
        if isinstance(_relay, Unset):
            relay = UNSET
        else:
            relay = MachineSidecarListRelay.from_dict(_relay)

        machine_sidecar_list = cls(
            object_=object_,
            data=data,
            relay=relay,
        )

        machine_sidecar_list.additional_properties = d
        return machine_sidecar_list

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
