from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.machine_cost_cost_status import MachineCostCostStatus
from ..models.machine_cost_estimated_rate_source import MachineCostEstimatedRateSource
from ..types import UNSET, Unset

T = TypeVar("T", bound="MachineCost")


@_attrs_define
class MachineCost:
    """What the provider billed for this machine, as the provider reports it. Returned by
    `GET /v1/machines/{machine_id}` and `GET /v1/machines`, and left out of the
    other machine responses. It covers every provider machine the create started, a
    provider that Meadow moved on from included. `cost` is never Meadow's own
    figure: no list price times time, and nothing while the machine runs. The one
    figure of Meadow's own is `egress_cost`, kept apart.

    - `provider_reported`: `cost` is the sum of what the provider billed, read from
      the provider after the machine ended. Daytona, Modal and Blaxel report dollars per
      machine. `cost_reason` is `vendor_never_started` when the provider billed nothing
      because no machine started there.
    - `price_unknown`: `cost` is null. Unknown never means free. `cost_reason`
      says why: `running` (the machine has not ended), `awaiting_vendor` (it has
      ended and Meadow has not yet read the provider's figure: Daytona's and
      Modal's are usually readable within minutes, Blaxel's 30 minutes after the end), `vendor_window_unavailable` (it
    has ended and
      Meadow can no longer read the provider's figure: the account stores no key for
      the provider, or the machine ended more than 4 days ago),
      `provider_reports_no_machine_cost` (this provider does not report a cost per
      machine to Meadow: every provider but Daytona, Modal and Blaxel, and a Daytona
      macOS machine), or `not_recorded` (no usage
      record exists yet, or the create never reached a provider). When one provider
      machine of the create has no cost, `cost` is null for the whole machine.

        Attributes:
            currency (str): The currency of `cost`.
            cost_status (MachineCostCostStatus): Where the cost came from. See above.
            cost (float | None | Unset): What the provider billed, summed over every provider machine this create started.
                Null when `cost_status` is `price_unknown`.
            cost_reason (None | str | Unset): Why the cost is null, or `vendor_never_started` for a cost of 0. Null
                otherwise.
            billed_from (datetime.datetime | None | Unset): When the provider began to bill the first provider machine of
                this create, as the provider reports it. Null until Meadow has read the provider's billed time.
            billed_to (datetime.datetime | None | Unset): When the provider stopped billing the last provider machine, as
                the provider reports it. Null until Meadow has read the billed time of every provider machine of the create.
            billed_seconds (float | None | Unset): Seconds the provider billed, added over the provider machines whose
                billed time Meadow has read. Null until it has read one. Meadow's own count of time is `machine_seconds` in `GET
                /v1/usage`.
            egress_cost (float | None | Unset): The data the machine sent out, priced at the provider's list egress price
                with no free allowance taken off: `network_usage.egress_bytes` times
                `egress.usd_per_gib` of the provider in `GET /v1/providers`. It is Meadow's
                figure, kept apart from `cost`, and it counts toward key limits and hard
                budgets on top of the machine's other charge. It is 0 on a provider that
                lists no egress price, and only goes up. Null when `network_usage.status` is
                `unknown`. Left out of responses other than `GET /v1/machines/{machine_id}`
                and `GET /v1/machines`.
            estimated_hourly_rate (None | str | Unset): Estimated US dollars per hour for a creating, running, or paused
                machine.
                Meadow uses list prices from `GET /v1/pricing` for the provider, region,
                size, and state. The estimate excludes provider options such as spot pricing.
                It stays separate from the cost the provider reports.
                Null for reserved, queued, or ended machines and when Meadow lacks a
                serving provider or a current price.
            estimated_rate_source (MachineCostEstimatedRateSource | None | Unset): `list_price` means Meadow used `GET
                /v1/pricing`. This includes estimates
                that assume a default disk size when Daytona omits it. The source is
                null when `estimated_hourly_rate` is null.
    """

    currency: str
    cost_status: MachineCostCostStatus
    cost: float | None | Unset = UNSET
    cost_reason: None | str | Unset = UNSET
    billed_from: datetime.datetime | None | Unset = UNSET
    billed_to: datetime.datetime | None | Unset = UNSET
    billed_seconds: float | None | Unset = UNSET
    egress_cost: float | None | Unset = UNSET
    estimated_hourly_rate: None | str | Unset = UNSET
    estimated_rate_source: MachineCostEstimatedRateSource | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        currency = self.currency

        cost_status = self.cost_status.value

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

        billed_seconds: float | None | Unset
        if isinstance(self.billed_seconds, Unset):
            billed_seconds = UNSET
        else:
            billed_seconds = self.billed_seconds

        egress_cost: float | None | Unset
        if isinstance(self.egress_cost, Unset):
            egress_cost = UNSET
        else:
            egress_cost = self.egress_cost

        estimated_hourly_rate: None | str | Unset
        if isinstance(self.estimated_hourly_rate, Unset):
            estimated_hourly_rate = UNSET
        else:
            estimated_hourly_rate = self.estimated_hourly_rate

        estimated_rate_source: None | str | Unset
        if isinstance(self.estimated_rate_source, Unset):
            estimated_rate_source = UNSET
        elif isinstance(self.estimated_rate_source, MachineCostEstimatedRateSource):
            estimated_rate_source = self.estimated_rate_source.value
        else:
            estimated_rate_source = self.estimated_rate_source

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "currency": currency,
                "cost_status": cost_status,
            }
        )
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
        if egress_cost is not UNSET:
            field_dict["egress_cost"] = egress_cost
        if estimated_hourly_rate is not UNSET:
            field_dict["estimated_hourly_rate"] = estimated_hourly_rate
        if estimated_rate_source is not UNSET:
            field_dict["estimated_rate_source"] = estimated_rate_source

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        currency = d.pop("currency")

        cost_status = MachineCostCostStatus(d.pop("cost_status"))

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

        def _parse_billed_seconds(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        billed_seconds = _parse_billed_seconds(d.pop("billed_seconds", UNSET))

        def _parse_egress_cost(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        egress_cost = _parse_egress_cost(d.pop("egress_cost", UNSET))

        def _parse_estimated_hourly_rate(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        estimated_hourly_rate = _parse_estimated_hourly_rate(d.pop("estimated_hourly_rate", UNSET))

        def _parse_estimated_rate_source(data: object) -> MachineCostEstimatedRateSource | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                estimated_rate_source_type_1 = MachineCostEstimatedRateSource(data)

                return estimated_rate_source_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MachineCostEstimatedRateSource | None | Unset, data)

        estimated_rate_source = _parse_estimated_rate_source(d.pop("estimated_rate_source", UNSET))

        machine_cost = cls(
            currency=currency,
            cost_status=cost_status,
            cost=cost,
            cost_reason=cost_reason,
            billed_from=billed_from,
            billed_to=billed_to,
            billed_seconds=billed_seconds,
            egress_cost=egress_cost,
            estimated_hourly_rate=estimated_hourly_rate,
            estimated_rate_source=estimated_rate_source,
        )

        machine_cost.additional_properties = d
        return machine_cost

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
