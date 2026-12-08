from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.machine_route_candidate_provider import MachineRouteCandidateProvider
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.machine_provider_health import MachineProviderHealth


T = TypeVar("T", bound="MachineRouteCandidate")


@_attrs_define
class MachineRouteCandidate:
    """
    Attributes:
        provider (MachineRouteCandidateProvider):
        skipped (bool): True when the circuit breaker moved this provider to the end. It is still tried if every
            provider before it fails.
        probe (bool): True when the breaker's cooldown has ended and this create would be the one that tries the
            provider again in its usual place.
        create_timeout_seconds (int): How long the create would wait on this provider before it tries the next one.
        cost_status (str): `price_table`, `price_estimated` or `price_unknown`, as on the machine `cost` object.
        health (MachineProviderHealth): What Meadow remembers about recent machine creates on this provider with this
            account's key. Present for machine providers (`daytona`, `modal`, `e2b`, `blaxel`, `vercel`, `instabox`, `boat`,
            `primeintellect`, `munito`, `blacksmith`, `hyperbrowser`, `boxesdev`, `sail`, `openrelay`, `agent37`, `kernel`,
            `offstage`, `starsling`) only. It is a circuit breaker.
            `closed`: the provider is tried in its usual place. `open`: it failed lately, so a
            create with another provider in its route tries the other one first, until
            `retry_at`. `half_open`: one create is trying it again, and that create's result
            closes it or opens it again. A provider opens after 3 failed creates in a row
            within 10 minutes (timeout or provider error), for 60 seconds, or after one quota,
            capacity or rate limit answer, for 30 seconds. A rejected key (401 or 403) does
            not count. An order the caller or the project set moves an open provider only
            on a hard signal: a quota or capacity answer, or the 3 failures in a row. A
            route with one provider is never reordered. Storing the key again clears it.
        reason (None | str | Unset): With `skipped`: the reason code that opened the breaker, as in
            `skipped_providers[].reason`. Null otherwise.
        cost_per_hour (float | None | Unset): The list price of the size asked for at this provider, or of the size the
            provider always grants for the create, as for an E2B MCP gateway. Null when the price table has none.
        cost_reason (None | str | Unset): Why the price is an estimate or unknown. `default_disk_assumed`: the request
            has no `disk_mb`, so the Daytona price uses the disk Daytona grants most often when none is asked for.
            `minimum_charge`: the create buys a machine for a fixed period, such as an InstaBox macOS lease (24 hours, 12
            USD at least); `cost_per_hour` is the lease's price an hour plus what the machine may cost on top while it runs,
            and the create is charged at least the minimum. Null with `price_table`.
        median_create_ms (int | Unset): With `sort` `latency`: the median time from Meadow's create call to running over
            this account's last 20 creates this provider served in the past 24 hours. Left out when there were none, and
            with any other sort.
        billing (str | Unset): `direct`: the provider bills the account behind the project's provider key. Always
            `direct`.
    """

    provider: MachineRouteCandidateProvider
    skipped: bool
    probe: bool
    create_timeout_seconds: int
    cost_status: str
    health: MachineProviderHealth
    reason: None | str | Unset = UNSET
    cost_per_hour: float | None | Unset = UNSET
    cost_reason: None | str | Unset = UNSET
    median_create_ms: int | Unset = UNSET
    billing: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        provider = self.provider.value

        skipped = self.skipped

        probe = self.probe

        create_timeout_seconds = self.create_timeout_seconds

        cost_status = self.cost_status

        health = self.health.to_dict()

        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason

        cost_per_hour: float | None | Unset
        if isinstance(self.cost_per_hour, Unset):
            cost_per_hour = UNSET
        else:
            cost_per_hour = self.cost_per_hour

        cost_reason: None | str | Unset
        if isinstance(self.cost_reason, Unset):
            cost_reason = UNSET
        else:
            cost_reason = self.cost_reason

        median_create_ms = self.median_create_ms

        billing = self.billing

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "provider": provider,
                "skipped": skipped,
                "probe": probe,
                "create_timeout_seconds": create_timeout_seconds,
                "cost_status": cost_status,
                "health": health,
            }
        )
        if reason is not UNSET:
            field_dict["reason"] = reason
        if cost_per_hour is not UNSET:
            field_dict["cost_per_hour"] = cost_per_hour
        if cost_reason is not UNSET:
            field_dict["cost_reason"] = cost_reason
        if median_create_ms is not UNSET:
            field_dict["median_create_ms"] = median_create_ms
        if billing is not UNSET:
            field_dict["billing"] = billing

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.machine_provider_health import MachineProviderHealth  # noqa: PLC0415

        d = dict(src_dict)
        provider = MachineRouteCandidateProvider(d.pop("provider"))

        skipped = d.pop("skipped")

        probe = d.pop("probe")

        create_timeout_seconds = d.pop("create_timeout_seconds")

        cost_status = d.pop("cost_status")

        health = MachineProviderHealth.from_dict(d.pop("health"))

        def _parse_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason = _parse_reason(d.pop("reason", UNSET))

        def _parse_cost_per_hour(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        cost_per_hour = _parse_cost_per_hour(d.pop("cost_per_hour", UNSET))

        def _parse_cost_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cost_reason = _parse_cost_reason(d.pop("cost_reason", UNSET))

        median_create_ms = d.pop("median_create_ms", UNSET)

        billing = d.pop("billing", UNSET)

        machine_route_candidate = cls(
            provider=provider,
            skipped=skipped,
            probe=probe,
            create_timeout_seconds=create_timeout_seconds,
            cost_status=cost_status,
            health=health,
            reason=reason,
            cost_per_hour=cost_per_hour,
            cost_reason=cost_reason,
            median_create_ms=median_create_ms,
            billing=billing,
        )

        machine_route_candidate.additional_properties = d
        return machine_route_candidate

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
