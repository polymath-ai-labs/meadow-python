from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MachineAlwaysOnWindow")


@_attrs_define
class MachineAlwaysOnWindow:
    """What an always-on machine has cost Meadow's counters so far and what it holds now.
    These are Meadow's figures at the provider's list price, the ones the key's
    `limit` and hard budgets count. They are not the provider's bill: `cost` is that,
    once the machine has ended.

        Attributes:
            charged_usd (float): Charged to the key's `limit` and the hard budgets so far: list price times the time the
                machine has run or been paused, until the provider's figure replaces it after the end, plus the egress measured
                so far.
            held_usd (float): Held for the current window: 24 hours at list price. 0 once the machine has ended.
            window_ends_at (datetime.datetime): When the current window's hold ends.
            renewals (int): Renewals that held a new window.
            next_renewal_at (datetime.datetime | None | Unset): When Meadow renews the hold next: 2 hours before the window
                ends, or 15 minutes after a refused renewal. Null once the machine has ended.
    """

    charged_usd: float
    held_usd: float
    window_ends_at: datetime.datetime
    renewals: int
    next_renewal_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        charged_usd = self.charged_usd

        held_usd = self.held_usd

        window_ends_at = self.window_ends_at.isoformat()

        renewals = self.renewals

        next_renewal_at: None | str | Unset
        if isinstance(self.next_renewal_at, Unset):
            next_renewal_at = UNSET
        elif isinstance(self.next_renewal_at, datetime.datetime):
            next_renewal_at = self.next_renewal_at.isoformat()
        else:
            next_renewal_at = self.next_renewal_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "charged_usd": charged_usd,
                "held_usd": held_usd,
                "window_ends_at": window_ends_at,
                "renewals": renewals,
            }
        )
        if next_renewal_at is not UNSET:
            field_dict["next_renewal_at"] = next_renewal_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        charged_usd = d.pop("charged_usd")

        held_usd = d.pop("held_usd")

        window_ends_at = datetime.datetime.fromisoformat(d.pop("window_ends_at"))

        renewals = d.pop("renewals")

        def _parse_next_renewal_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                next_renewal_at_type_0 = datetime.datetime.fromisoformat(data)

                return next_renewal_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        next_renewal_at = _parse_next_renewal_at(d.pop("next_renewal_at", UNSET))

        machine_always_on_window = cls(
            charged_usd=charged_usd,
            held_usd=held_usd,
            window_ends_at=window_ends_at,
            renewals=renewals,
            next_renewal_at=next_renewal_at,
        )

        machine_always_on_window.additional_properties = d
        return machine_always_on_window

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
