from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="PricingSandboxFee")


@_attrs_define
class PricingSandboxFee:
    """A provider charge that is not a rate per hour of a running sandbox. Meadow does not hold or charge it.

    Attributes:
        item (str): What is charged, such as `sandbox_creation`, `data_transfer`, `snapshot_storage`, `standby_storage`,
            `paused_disk` or `extra_start`. Example: snapshot_storage.
        usd (str): US dollars per `unit`. Example: 0.08.
        unit (str): The unit, such as `create`, `GB`, `GiB-hour` or `GB-month`. Example: GB-month.
    """

    item: str
    usd: str
    unit: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        item = self.item

        usd = self.usd

        unit = self.unit

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "item": item,
                "usd": usd,
                "unit": unit,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        item = d.pop("item")

        usd = d.pop("usd")

        unit = d.pop("unit")

        pricing_sandbox_fee = cls(
            item=item,
            usd=usd,
            unit=unit,
        )

        pricing_sandbox_fee.additional_properties = d
        return pricing_sandbox_fee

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
