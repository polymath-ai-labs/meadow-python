from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.sandbox_network_usage_status import SandboxNetworkUsageStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.sandbox_egress_cap import SandboxEgressCap


T = TypeVar("T", bound="SandboxNetworkUsage")


@_attrs_define
class SandboxNetworkUsage:
    """The data the sandbox sent and received, summed over every provider sandbox the
    create started. Returned by `GET /v1/sandboxes/{sandbox_id}` and
    `GET /v1/sandboxes`, and left out of the other sandbox responses.

    Meadow reads the network interface counters inside the sandbox about once a
    minute while it runs, and again before it pauses, ends or reaches
    `expires_at`. A root user in the sandbox can change or route around those
    counters, so a `measured` figure is a floor.

    - `measured`: Meadow's readings cover the sandbox's life up to the last read.
    - `partial`: the sandbox ended before Meadow's last read, so the figure leaves
      out what it sent after the reading before. It is still charged.
    - `provider_reported`: the provider's own figure. No provider on main reports
      one yet.
    - `unknown`: no figure. The provider configuration is not measured (see
      `network_usage` in `GET /v1/providers`), or no reading has succeeded yet.
      Unknown never means none was sent.

        Attributes:
            status (SandboxNetworkUsageStatus): How far the figure can be trusted. See above.
            egress_bytes (int | None | Unset): Bytes sent out. Null when `status` is `unknown`.
            ingress_bytes (int | None | Unset): Bytes received. Null when `status` is `unknown`.
            read_at (datetime.datetime | None | Unset): When Meadow last read the counters. Null when it has not.
            egress_cap (None | SandboxEgressCap | Unset): Set once the sandbox reached its `max_egress_gb`. Null otherwise.
    """

    status: SandboxNetworkUsageStatus
    egress_bytes: int | None | Unset = UNSET
    ingress_bytes: int | None | Unset = UNSET
    read_at: datetime.datetime | None | Unset = UNSET
    egress_cap: None | SandboxEgressCap | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        from ..models.sandbox_egress_cap import SandboxEgressCap  # noqa: PLC0415

        status = self.status.value

        egress_bytes: int | None | Unset
        if isinstance(self.egress_bytes, Unset):
            egress_bytes = UNSET
        else:
            egress_bytes = self.egress_bytes

        ingress_bytes: int | None | Unset
        if isinstance(self.ingress_bytes, Unset):
            ingress_bytes = UNSET
        else:
            ingress_bytes = self.ingress_bytes

        read_at: None | str | Unset
        if isinstance(self.read_at, Unset):
            read_at = UNSET
        elif isinstance(self.read_at, datetime.datetime):
            read_at = self.read_at.isoformat()
        else:
            read_at = self.read_at

        egress_cap: dict[str, Any] | None | Unset
        if isinstance(self.egress_cap, Unset):
            egress_cap = UNSET
        elif isinstance(self.egress_cap, SandboxEgressCap):
            egress_cap = self.egress_cap.to_dict()
        else:
            egress_cap = self.egress_cap

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "status": status,
            }
        )
        if egress_bytes is not UNSET:
            field_dict["egress_bytes"] = egress_bytes
        if ingress_bytes is not UNSET:
            field_dict["ingress_bytes"] = ingress_bytes
        if read_at is not UNSET:
            field_dict["read_at"] = read_at
        if egress_cap is not UNSET:
            field_dict["egress_cap"] = egress_cap

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.sandbox_egress_cap import SandboxEgressCap  # noqa: PLC0415

        d = dict(src_dict)
        status = SandboxNetworkUsageStatus(d.pop("status"))

        def _parse_egress_bytes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        egress_bytes = _parse_egress_bytes(d.pop("egress_bytes", UNSET))

        def _parse_ingress_bytes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        ingress_bytes = _parse_ingress_bytes(d.pop("ingress_bytes", UNSET))

        def _parse_read_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                read_at_type_0 = datetime.datetime.fromisoformat(data)

                return read_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        read_at = _parse_read_at(d.pop("read_at", UNSET))

        def _parse_egress_cap(data: object) -> None | SandboxEgressCap | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                egress_cap_type_0 = SandboxEgressCap.from_dict(data)

                return egress_cap_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SandboxEgressCap | Unset, data)

        egress_cap = _parse_egress_cap(d.pop("egress_cap", UNSET))

        sandbox_network_usage = cls(
            status=status,
            egress_bytes=egress_bytes,
            ingress_bytes=ingress_bytes,
            read_at=read_at,
            egress_cap=egress_cap,
        )

        sandbox_network_usage.additional_properties = d
        return sandbox_network_usage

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
