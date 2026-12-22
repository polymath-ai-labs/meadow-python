from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.provider_configuration_network_usage import ProviderConfigurationNetworkUsage
from ..types import UNSET, Unset

T = TypeVar("T", bound="ProviderConfiguration")


@_attrs_define
class ProviderConfiguration:
    """
    Attributes:
        isolation (str): How the machine is kept apart from others on the host: `host` (owner-only
            host execution on an enrolled BYOC node), `container` (a container on a
            shared kernel), `gvisor` (a container under gVisor's user-space kernel) or
            `vm` (a virtual machine).
        os (list[str]): The operating systems it starts.
        gpus (list[str]): The GPU types it offers.
        max_timeout_seconds (int | None): The longest `timeout_seconds` it takes. Null means no limit.
        capabilities (list[str]): The capability names it has. See `capabilities` in `GET /v1/providers`.
        max_cpu (int | Unset): Maximum vCPU supported on this configuration, when enforced by the provider adapter.
            Omitted when unknown or plan-dependent.
        max_memory_mb (int | Unset): Maximum memory in MiB supported on this configuration, when enforced by the
            provider adapter. Omitted when unknown or plan-dependent.
        max_disk_mb (int | Unset): Maximum disk in MiB on the largest shape for this configuration (per GPU on
            configurations that scale disk with GPU count, such as Daytona GPU machines). Enforced during routing: requests
            above this limit exclude the configuration with requirement `resources.disk_mb`. Omitted when unknown or plan-
            dependent.
        supports_public_ports (bool | Unset): True when this configuration supports publishing a declared port, public
            ports are enabled for the caller, and the project has `allow_public_ports` set to true.
        reserved_period_seconds (int | None | Unset): Set when each create on this configuration buys a whole machine
            for this many
            seconds, charged in full even when the machine ends early: 86400 for Daytona
            macOS, where Apple's licence leases a Mac for at least 24 hours. Such a
            configuration takes a create only with its `os` and
            `reservation.accept_minimum_charge: true`. Null for the others.
        regions (list[str] | Unset): The regions a create's `region` may name on this configuration, in the
            provider's own names: Daytona's targets, Modal's regions, Vercel's region codes
            and Blaxel's region codes. The same name on two providers is each provider's
            own region. Empty when the configuration takes no region. Present only where
            the `sandbox-region` feature flag is on.
        network_usage (ProviderConfigurationNetworkUsage | Unset): `measured`: Meadow reads a machine's network counters
            on this configuration, so
            its machines show `network_usage` bytes, are charged egress and obey
            `max_egress_gb`. Listed only after a live test sent a known number of bytes
            out and the counters matched. `unknown`: Meadow has no figure, charges no
            egress, and `max_egress_gb` does nothing.
    """

    isolation: str
    os: list[str]
    gpus: list[str]
    max_timeout_seconds: int | None
    capabilities: list[str]
    max_cpu: int | Unset = UNSET
    max_memory_mb: int | Unset = UNSET
    max_disk_mb: int | Unset = UNSET
    supports_public_ports: bool | Unset = UNSET
    reserved_period_seconds: int | None | Unset = UNSET
    regions: list[str] | Unset = UNSET
    network_usage: ProviderConfigurationNetworkUsage | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        isolation = self.isolation

        os = self.os

        gpus = self.gpus

        max_timeout_seconds: int | None
        max_timeout_seconds = self.max_timeout_seconds

        capabilities = self.capabilities

        max_cpu = self.max_cpu

        max_memory_mb = self.max_memory_mb

        max_disk_mb = self.max_disk_mb

        supports_public_ports = self.supports_public_ports

        reserved_period_seconds: int | None | Unset
        if isinstance(self.reserved_period_seconds, Unset):
            reserved_period_seconds = UNSET
        else:
            reserved_period_seconds = self.reserved_period_seconds

        regions: list[str] | Unset = UNSET
        if not isinstance(self.regions, Unset):
            regions = self.regions

        network_usage: str | Unset = UNSET
        if not isinstance(self.network_usage, Unset):
            network_usage = self.network_usage.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "isolation": isolation,
                "os": os,
                "gpus": gpus,
                "max_timeout_seconds": max_timeout_seconds,
                "capabilities": capabilities,
            }
        )
        if max_cpu is not UNSET:
            field_dict["max_cpu"] = max_cpu
        if max_memory_mb is not UNSET:
            field_dict["max_memory_mb"] = max_memory_mb
        if max_disk_mb is not UNSET:
            field_dict["max_disk_mb"] = max_disk_mb
        if supports_public_ports is not UNSET:
            field_dict["supports_public_ports"] = supports_public_ports
        if reserved_period_seconds is not UNSET:
            field_dict["reserved_period_seconds"] = reserved_period_seconds
        if regions is not UNSET:
            field_dict["regions"] = regions
        if network_usage is not UNSET:
            field_dict["network_usage"] = network_usage

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        isolation = d.pop("isolation")

        os = cast(list[str], d.pop("os"))

        gpus = cast(list[str], d.pop("gpus"))

        def _parse_max_timeout_seconds(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        max_timeout_seconds = _parse_max_timeout_seconds(d.pop("max_timeout_seconds"))

        capabilities = cast(list[str], d.pop("capabilities"))

        max_cpu = d.pop("max_cpu", UNSET)

        max_memory_mb = d.pop("max_memory_mb", UNSET)

        max_disk_mb = d.pop("max_disk_mb", UNSET)

        supports_public_ports = d.pop("supports_public_ports", UNSET)

        def _parse_reserved_period_seconds(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        reserved_period_seconds = _parse_reserved_period_seconds(d.pop("reserved_period_seconds", UNSET))

        regions = cast(list[str], d.pop("regions", UNSET))

        _network_usage = d.pop("network_usage", UNSET)
        network_usage: ProviderConfigurationNetworkUsage | Unset
        if isinstance(_network_usage, Unset):
            network_usage = UNSET
        else:
            network_usage = ProviderConfigurationNetworkUsage(_network_usage)

        provider_configuration = cls(
            isolation=isolation,
            os=os,
            gpus=gpus,
            max_timeout_seconds=max_timeout_seconds,
            capabilities=capabilities,
            max_cpu=max_cpu,
            max_memory_mb=max_memory_mb,
            max_disk_mb=max_disk_mb,
            supports_public_ports=supports_public_ports,
            reserved_period_seconds=reserved_period_seconds,
            regions=regions,
            network_usage=network_usage,
        )

        provider_configuration.additional_properties = d
        return provider_configuration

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
