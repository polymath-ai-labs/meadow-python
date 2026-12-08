from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="MachineSidecarProxy")


@_attrs_define
class MachineSidecarProxy:
    """Send the main container's outbound TCP/443 traffic through one sidecar. The
    sidecar sees every such connection. Refused with `agent`, `model_access`,
    `machine_access`, `egress_secrets` and `network.block_all`. While the sidecar
    does not run, that traffic fails.

        Attributes:
            sidecar (str): The name of one of `sidecars`.
            consent (str): `route_outbound_tcp_443_via:` followed by the sidecar's name, exactly.
    """

    sidecar: str
    consent: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        sidecar = self.sidecar

        consent = self.consent

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "sidecar": sidecar,
                "consent": consent,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        sidecar = d.pop("sidecar")

        consent = d.pop("consent")

        machine_sidecar_proxy = cls(
            sidecar=sidecar,
            consent=consent,
        )

        machine_sidecar_proxy.additional_properties = d
        return machine_sidecar_proxy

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
