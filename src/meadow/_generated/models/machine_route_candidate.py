from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.machine_route_candidate_isolation import MachineRouteCandidateIsolation
from ..models.machine_route_candidate_provider import MachineRouteCandidateProvider
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.machine_provider_health import MachineProviderHealth
    from ..models.machine_route_gpu import MachineRouteGPU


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
            `offstage`, `starsling`, `digitalocean`, `boxd`, `byoc`, `aws`, `gcp`, `runpod`, `lambda`, `beam`) only. It is a
            circuit breaker.
            `closed`: the provider is tried in its usual place. `open`: it failed lately, so a
            create with another provider in its route tries the other one first, until
            `retry_at`. `half_open`: one create is trying it again, and that create's result
            closes it or opens it again. A provider opens after 3 failed creates in a row
            within 10 minutes (timeout or provider error), for 60 seconds, or after one quota,
            capacity or rate limit answer, for 30 seconds. A rejected key (401 or 403) does
            not count. An order the caller or the project set moves an open provider only
            on a hard signal: a quota or capacity answer, or the 3 failures in a row. A
            route with one provider is never reordered. Storing the key again clears it.
        provider_key (None | str | Unset): Name of the stored provider key that a create on this provider would use, or
            null when none could be resolved.
        configuration (str | Unset): The configuration ID selected for this candidate, such as `gvisor`, `gpu`,
            `headless`, `gui`, `macos`, or `vm`.
        isolation (MachineRouteCandidateIsolation | Unset): The isolation boundary of the selected configuration.
        reserved_period_seconds (int | None | Unset): Fixed minimum lease period in seconds when the selected
            configuration buys a whole machine for a fixed period (for example 86400 for a 24-hour Daytona or InstaBox Mac
            lease). Null for per-second billing.
        gpu (MachineRouteGPU | None | Unset): When the request asks for a GPU, the matched GPU model and count for this
            candidate. Null for CPU-only requests.
        reason (None | str | Unset): With `skipped`: the reason code that opened the breaker, as in
            `skipped_providers[].reason`. Null otherwise.
        cost_per_hour (float | None | Unset): The list price of the size asked for at this provider, or of the size the
            provider always grants for the create, as for an E2B MCP gateway. Null when the price table has none.
        estimated_hold_usd (float | None | Unset): Estimated spend hold in USD for this candidate at the requested
            lifetime, or the whole-period lease charge plus running rate for reserved configurations. Null when the price is
            unknown.
        cost_reason (None | str | Unset): Why the price is an estimate or unknown. `default_disk_assumed`: the request
            has no `disk_mb`, so the Daytona price uses the disk Daytona grants most often when none is asked for.
            `minimum_charge`: the create buys a machine for a fixed period, such as an InstaBox macOS lease (24 hours, 12
            USD at least); `cost_per_hour` is the lease's price an hour plus what the machine may cost on top while it runs,
            and the create is charged at least the minimum. Null with `price_table`.
        max_hold_usd (float | None | Unset): Maximum USD spend hold Meadow would reserve for this candidate before
            calling the provider, computed from the create lifetime and hold rules without reserving anything. Null when the
            provider price is unknown or cannot be held.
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
    provider_key: None | str | Unset = UNSET
    configuration: str | Unset = UNSET
    isolation: MachineRouteCandidateIsolation | Unset = UNSET
    reserved_period_seconds: int | None | Unset = UNSET
    gpu: MachineRouteGPU | None | Unset = UNSET
    reason: None | str | Unset = UNSET
    cost_per_hour: float | None | Unset = UNSET
    estimated_hold_usd: float | None | Unset = UNSET
    cost_reason: None | str | Unset = UNSET
    max_hold_usd: float | None | Unset = UNSET
    median_create_ms: int | Unset = UNSET
    billing: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        from ..models.machine_route_gpu import MachineRouteGPU  # noqa: PLC0415

        provider = self.provider.value

        skipped = self.skipped

        probe = self.probe

        create_timeout_seconds = self.create_timeout_seconds

        cost_status = self.cost_status

        health = self.health.to_dict()

        provider_key: None | str | Unset
        if isinstance(self.provider_key, Unset):
            provider_key = UNSET
        else:
            provider_key = self.provider_key

        configuration = self.configuration

        isolation: str | Unset = UNSET
        if not isinstance(self.isolation, Unset):
            isolation = self.isolation.value

        reserved_period_seconds: int | None | Unset
        if isinstance(self.reserved_period_seconds, Unset):
            reserved_period_seconds = UNSET
        else:
            reserved_period_seconds = self.reserved_period_seconds

        gpu: dict[str, Any] | None | Unset
        if isinstance(self.gpu, Unset):
            gpu = UNSET
        elif isinstance(self.gpu, MachineRouteGPU):
            gpu = self.gpu.to_dict()
        else:
            gpu = self.gpu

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

        estimated_hold_usd: float | None | Unset
        if isinstance(self.estimated_hold_usd, Unset):
            estimated_hold_usd = UNSET
        else:
            estimated_hold_usd = self.estimated_hold_usd

        cost_reason: None | str | Unset
        if isinstance(self.cost_reason, Unset):
            cost_reason = UNSET
        else:
            cost_reason = self.cost_reason

        max_hold_usd: float | None | Unset
        if isinstance(self.max_hold_usd, Unset):
            max_hold_usd = UNSET
        else:
            max_hold_usd = self.max_hold_usd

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
        if provider_key is not UNSET:
            field_dict["provider_key"] = provider_key
        if configuration is not UNSET:
            field_dict["configuration"] = configuration
        if isolation is not UNSET:
            field_dict["isolation"] = isolation
        if reserved_period_seconds is not UNSET:
            field_dict["reserved_period_seconds"] = reserved_period_seconds
        if gpu is not UNSET:
            field_dict["gpu"] = gpu
        if reason is not UNSET:
            field_dict["reason"] = reason
        if cost_per_hour is not UNSET:
            field_dict["cost_per_hour"] = cost_per_hour
        if estimated_hold_usd is not UNSET:
            field_dict["estimated_hold_usd"] = estimated_hold_usd
        if cost_reason is not UNSET:
            field_dict["cost_reason"] = cost_reason
        if max_hold_usd is not UNSET:
            field_dict["max_hold_usd"] = max_hold_usd
        if median_create_ms is not UNSET:
            field_dict["median_create_ms"] = median_create_ms
        if billing is not UNSET:
            field_dict["billing"] = billing

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.machine_provider_health import MachineProviderHealth  # noqa: PLC0415
        from ..models.machine_route_gpu import MachineRouteGPU  # noqa: PLC0415

        d = dict(src_dict)
        provider = MachineRouteCandidateProvider(d.pop("provider"))

        skipped = d.pop("skipped")

        probe = d.pop("probe")

        create_timeout_seconds = d.pop("create_timeout_seconds")

        cost_status = d.pop("cost_status")

        health = MachineProviderHealth.from_dict(d.pop("health"))

        def _parse_provider_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        provider_key = _parse_provider_key(d.pop("provider_key", UNSET))

        configuration = d.pop("configuration", UNSET)

        _isolation = d.pop("isolation", UNSET)
        isolation: MachineRouteCandidateIsolation | Unset
        if isinstance(_isolation, Unset):
            isolation = UNSET
        else:
            isolation = MachineRouteCandidateIsolation(_isolation)

        def _parse_reserved_period_seconds(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        reserved_period_seconds = _parse_reserved_period_seconds(d.pop("reserved_period_seconds", UNSET))

        def _parse_gpu(data: object) -> MachineRouteGPU | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                gpu_type_0 = MachineRouteGPU.from_dict(data)

                return gpu_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MachineRouteGPU | None | Unset, data)

        gpu = _parse_gpu(d.pop("gpu", UNSET))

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

        def _parse_estimated_hold_usd(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        estimated_hold_usd = _parse_estimated_hold_usd(d.pop("estimated_hold_usd", UNSET))

        def _parse_cost_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cost_reason = _parse_cost_reason(d.pop("cost_reason", UNSET))

        def _parse_max_hold_usd(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        max_hold_usd = _parse_max_hold_usd(d.pop("max_hold_usd", UNSET))

        median_create_ms = d.pop("median_create_ms", UNSET)

        billing = d.pop("billing", UNSET)

        machine_route_candidate = cls(
            provider=provider,
            skipped=skipped,
            probe=probe,
            create_timeout_seconds=create_timeout_seconds,
            cost_status=cost_status,
            health=health,
            provider_key=provider_key,
            configuration=configuration,
            isolation=isolation,
            reserved_period_seconds=reserved_period_seconds,
            gpu=gpu,
            reason=reason,
            cost_per_hour=cost_per_hour,
            estimated_hold_usd=estimated_hold_usd,
            cost_reason=cost_reason,
            max_hold_usd=max_hold_usd,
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
