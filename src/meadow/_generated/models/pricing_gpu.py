from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PricingGpu")


@_attrs_define
class PricingGpu:
    """One GPU type's price per hour. A price the provider does not sell is left out.

    Attributes:
        type_ (str):  Example: H100.
        source (str):
        checked (datetime.date):
        confirmed (bool):
        on_demand_hour (str | Unset):  Example: 3.9492.
        spot_hour (str | Unset):  Example: 2.47.
        on_demand_confirmed (bool | Unset): Set when only the on-demand price is confirmed and `confirmed` is false for
            the spot price.
    """

    type_: str
    source: str
    checked: datetime.date
    confirmed: bool
    on_demand_hour: str | Unset = UNSET
    spot_hour: str | Unset = UNSET
    on_demand_confirmed: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        source = self.source

        checked = self.checked.isoformat()

        confirmed = self.confirmed

        on_demand_hour = self.on_demand_hour

        spot_hour = self.spot_hour

        on_demand_confirmed = self.on_demand_confirmed

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "source": source,
                "checked": checked,
                "confirmed": confirmed,
            }
        )
        if on_demand_hour is not UNSET:
            field_dict["on_demand_hour"] = on_demand_hour
        if spot_hour is not UNSET:
            field_dict["spot_hour"] = spot_hour
        if on_demand_confirmed is not UNSET:
            field_dict["on_demand_confirmed"] = on_demand_confirmed

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = d.pop("type")

        source = d.pop("source")

        checked = datetime.date.fromisoformat(d.pop("checked"))

        confirmed = d.pop("confirmed")

        on_demand_hour = d.pop("on_demand_hour", UNSET)

        spot_hour = d.pop("spot_hour", UNSET)

        on_demand_confirmed = d.pop("on_demand_confirmed", UNSET)

        pricing_gpu = cls(
            type_=type_,
            source=source,
            checked=checked,
            confirmed=confirmed,
            on_demand_hour=on_demand_hour,
            spot_hour=spot_hour,
            on_demand_confirmed=on_demand_confirmed,
        )

        pricing_gpu.additional_properties = d
        return pricing_gpu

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
