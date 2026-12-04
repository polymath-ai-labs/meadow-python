from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.provider_egress_price_status import ProviderEgressPriceStatus

T = TypeVar("T", bound="ProviderEgressPrice")


@_attrs_define
class ProviderEgressPrice:
    """What the provider lists for data a sandbox sends out, as Meadow prices it for
    `egress_cost`. Meadow takes no free allowance off, because it cannot see the
    account's other traffic.

        Attributes:
            status (ProviderEgressPriceStatus): `listed`: read from the provider's pricing page on `checked_on`. `unknown`:
                Meadow has no price for it, and its sandboxes are charged no egress.
            usd_per_gib (float | None): US dollars per GiB (2^30 bytes) sent out. 0 when the provider lists no network
                charge. Null when `status` is `unknown`.
            free_allowance (None | str): The free allowance the provider lists, in its own words, for the account and not
                per sandbox. Null when it lists none.
            source (None | str): The pricing page the figure comes from.
            checked_on (datetime.date | None): When Meadow last read that page.
    """

    status: ProviderEgressPriceStatus
    usd_per_gib: float | None
    free_allowance: None | str
    source: None | str
    checked_on: datetime.date | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        status = self.status.value

        usd_per_gib: float | None
        usd_per_gib = self.usd_per_gib

        free_allowance: None | str
        free_allowance = self.free_allowance

        source: None | str
        source = self.source

        checked_on: None | str
        if isinstance(self.checked_on, datetime.date):
            checked_on = self.checked_on.isoformat()
        else:
            checked_on = self.checked_on

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "status": status,
                "usd_per_gib": usd_per_gib,
                "free_allowance": free_allowance,
                "source": source,
                "checked_on": checked_on,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        status = ProviderEgressPriceStatus(d.pop("status"))

        def _parse_usd_per_gib(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        usd_per_gib = _parse_usd_per_gib(d.pop("usd_per_gib"))

        def _parse_free_allowance(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        free_allowance = _parse_free_allowance(d.pop("free_allowance"))

        def _parse_source(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        source = _parse_source(d.pop("source"))

        def _parse_checked_on(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                checked_on_type_0 = datetime.date.fromisoformat(data)

                return checked_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        checked_on = _parse_checked_on(d.pop("checked_on"))

        provider_egress_price = cls(
            status=status,
            usd_per_gib=usd_per_gib,
            free_allowance=free_allowance,
            source=source,
            checked_on=checked_on,
        )

        provider_egress_price.additional_properties = d
        return provider_egress_price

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
