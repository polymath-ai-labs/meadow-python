from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.sandbox_cost_cost_status import SandboxCostCostStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="SandboxCost")


@_attrs_define
class SandboxCost:
    """What this sandbox costs at the vendor, so far. Returned by
    `GET /v1/sandboxes/{sandbox_id}` and `GET /v1/sandboxes`, and left out of the
    other sandbox responses. It is read from the usage records with the same
    arithmetic as `GET /v1/usage`, so the two agree: this object covers every
    vendor sandbox the create started, a provider that Meadow moved on from
    included, and its `cost` is what `sandbox_cost` in `/v1/usage` adds up for
    this sandbox over its whole life.

    It is a list price times time, not the vendor's invoice. `cost_status` says
    how far to trust it:

    - `price_table`: the size the vendor granted times its list price.
    - `price_estimated`: an estimate. `cost_reason` says why: `grant_unconfirmed`
      (the vendor has not yet confirmed the size, so the size asked for is priced),
      `spot_unconfirmed`, or `meadow_clock` (the sandbox has ended and its time is
      still Meadow's own count, which runs longer than the vendor's: Meadow has not
      yet read the time the vendor billed). A reason about the price is shown before
      `meadow_clock` when both apply.
    - `price_unknown`: no cost can be stated, and `cost` is null. Unknown never
      means free. `cost_reason` is `not_recorded` when no usage record exists yet
      (records are written about once a minute, and a create that never reached a
      vendor has none), or the reason the price table gives, such as a GPU type or
      a shape it has no price for.

        Attributes:
            currency (str): The currency of `cost_per_hour` and `cost`.
            cost_status (SandboxCostCostStatus): How the cost was reached. See above.
            cost_per_hour (float | None | Unset): The hourly list price of the vendor sandbox that serves this sandbox, or
                last served it. Null when no vendor sandbox served it or its price is unknown.
            cost (float | None | Unset): The cost so far across every vendor sandbox this create started. Null when
                `cost_status` is `price_unknown`.
            cost_reason (None | str | Unset): Why the cost is unknown or an estimate. Null with `price_table`.
            billed_from (datetime.datetime | None | Unset): When the first vendor sandbox of this create began to count: the
                moment Meadow asked the vendor for it. Null when there is no usage record.
            billed_to (datetime.datetime | None | Unset): When the last vendor sandbox stopped counting: the vendor
                confirmed it gone, or its own lifetime ended. Null while any is still counting. A deleted sandbox keeps
                counting, for up to about a minute, until the next usage record is written. `cost` is final once this is set and
                `cost_reason` is not `meadow_clock`: Meadow reads the time the vendor billed 2 minutes after the end, then again
                with a wait that doubles, for 4 days.
            billed_seconds (float | Unset): Seconds counted so far, added over the vendor sandboxes. It is `sandbox_seconds`
                in `GET /v1/usage` for this sandbox.
    """

    currency: str
    cost_status: SandboxCostCostStatus
    cost_per_hour: float | None | Unset = UNSET
    cost: float | None | Unset = UNSET
    cost_reason: None | str | Unset = UNSET
    billed_from: datetime.datetime | None | Unset = UNSET
    billed_to: datetime.datetime | None | Unset = UNSET
    billed_seconds: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        currency = self.currency

        cost_status = self.cost_status.value

        cost_per_hour: float | None | Unset
        if isinstance(self.cost_per_hour, Unset):
            cost_per_hour = UNSET
        else:
            cost_per_hour = self.cost_per_hour

        cost: float | None | Unset
        if isinstance(self.cost, Unset):
            cost = UNSET
        else:
            cost = self.cost

        cost_reason: None | str | Unset
        if isinstance(self.cost_reason, Unset):
            cost_reason = UNSET
        else:
            cost_reason = self.cost_reason

        billed_from: None | str | Unset
        if isinstance(self.billed_from, Unset):
            billed_from = UNSET
        elif isinstance(self.billed_from, datetime.datetime):
            billed_from = self.billed_from.isoformat()
        else:
            billed_from = self.billed_from

        billed_to: None | str | Unset
        if isinstance(self.billed_to, Unset):
            billed_to = UNSET
        elif isinstance(self.billed_to, datetime.datetime):
            billed_to = self.billed_to.isoformat()
        else:
            billed_to = self.billed_to

        billed_seconds = self.billed_seconds

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "currency": currency,
                "cost_status": cost_status,
            }
        )
        if cost_per_hour is not UNSET:
            field_dict["cost_per_hour"] = cost_per_hour
        if cost is not UNSET:
            field_dict["cost"] = cost
        if cost_reason is not UNSET:
            field_dict["cost_reason"] = cost_reason
        if billed_from is not UNSET:
            field_dict["billed_from"] = billed_from
        if billed_to is not UNSET:
            field_dict["billed_to"] = billed_to
        if billed_seconds is not UNSET:
            field_dict["billed_seconds"] = billed_seconds

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        currency = d.pop("currency")

        cost_status = SandboxCostCostStatus(d.pop("cost_status"))

        def _parse_cost_per_hour(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        cost_per_hour = _parse_cost_per_hour(d.pop("cost_per_hour", UNSET))

        def _parse_cost(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        cost = _parse_cost(d.pop("cost", UNSET))

        def _parse_cost_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cost_reason = _parse_cost_reason(d.pop("cost_reason", UNSET))

        def _parse_billed_from(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                billed_from_type_0 = datetime.datetime.fromisoformat(data)

                return billed_from_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        billed_from = _parse_billed_from(d.pop("billed_from", UNSET))

        def _parse_billed_to(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                billed_to_type_0 = datetime.datetime.fromisoformat(data)

                return billed_to_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        billed_to = _parse_billed_to(d.pop("billed_to", UNSET))

        billed_seconds = d.pop("billed_seconds", UNSET)

        sandbox_cost = cls(
            currency=currency,
            cost_status=cost_status,
            cost_per_hour=cost_per_hour,
            cost=cost,
            cost_reason=cost_reason,
            billed_from=billed_from,
            billed_to=billed_to,
            billed_seconds=billed_seconds,
        )

        sandbox_cost.additional_properties = d
        return sandbox_cost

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
