from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.machine_route_exclusion_provider import MachineRouteExclusionProvider
from ..types import UNSET, Unset

T = TypeVar("T", bound="MachineRouteExclusion")


@_attrs_define
class MachineRouteExclusion:
    """
    Attributes:
        provider (MachineRouteExclusionProvider):
        reason (str): `no_provider_key` or `unsupported`, as in `attempts[].reason`; `missing_capability` when no
            configuration of the provider has every name in `capabilities`; `snapshot_on_other_provider` when `snapshot_id`
            names a snapshot on another provider or key; `ignored` when `provider.ignore` names it; `os` when no
            configuration runs `os`; `reservation` when the only configuration that runs `os` buys a machine for a fixed
            period and the create did not send `allow_reserved_lease: true` or `reservation.accept_minimum_charge: true`, or
            asked for `count` above 1; `isolation` when no configuration at or above `isolation` also meets the rest of the
            request; `gpu` when no configuration offers a requested GPU alongside the rest of the request, or when every
            configuration that otherwise matches a CPU-only request requires a GPU; `timeout_seconds` when no configuration
            allows the requested `timeout_seconds` alongside the rest of the request; `volume_on_other_provider` when a
            volume in `volumes` is bound to another provider or key; `private_network_on_other_provider` when
            `private_network_id` names a network on another provider or key, or the provider has no private networks;
            `region` when the configuration does not list `region`, cannot place this create there, or a `provider.options`
            entry names another region; `exceeds_max_usd_per_hour` when the candidate hourly list price exceeds
            `provider.max_usd_per_hour`; `price_unknown` when the candidate hourly price is unknown under
            `provider.max_usd_per_hour`; `max_per_provider` when the provider already has `provider.max_per_provider` active
            machines in this project.
        requirement (None | str | Unset): What left the provider out. With `missing_capability`: the first capability
            the provider lacks. With the other filter reasons: the request field, `snapshot_id`, `volumes`,
            `private_network_id`, `provider.ignore`, `provider.max_usd_per_hour`, `provider.max_per_provider`, `os`,
            `isolation`, `gpu`, `timeout_seconds`, `region`, `reservation.accept_minimum_charge` or `count`. Optional with
            `unsupported`: set to the offending field when a structured limit or placement rule excluded the provider (for
            example `resources.disk_mb`, `resources.cpu`, `resources.memory_mb`, or `provider`), and null otherwise. Null
            with `no_provider_key`.
        detail (None | str | Unset): What the provider cannot meet, for `unsupported`.
    """

    provider: MachineRouteExclusionProvider
    reason: str
    requirement: None | str | Unset = UNSET
    detail: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        provider = self.provider.value

        reason = self.reason

        requirement: None | str | Unset
        if isinstance(self.requirement, Unset):
            requirement = UNSET
        else:
            requirement = self.requirement

        detail: None | str | Unset
        if isinstance(self.detail, Unset):
            detail = UNSET
        else:
            detail = self.detail

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "provider": provider,
                "reason": reason,
            }
        )
        if requirement is not UNSET:
            field_dict["requirement"] = requirement
        if detail is not UNSET:
            field_dict["detail"] = detail

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        provider = MachineRouteExclusionProvider(d.pop("provider"))

        reason = d.pop("reason")

        def _parse_requirement(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        requirement = _parse_requirement(d.pop("requirement", UNSET))

        def _parse_detail(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        detail = _parse_detail(d.pop("detail", UNSET))

        machine_route_exclusion = cls(
            provider=provider,
            reason=reason,
            requirement=requirement,
            detail=detail,
        )

        machine_route_exclusion.additional_properties = d
        return machine_route_exclusion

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
