from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.sandbox_sidecar_create import SandboxSidecarCreate


T = TypeVar("T", bound="SandboxSidecars")


@_attrs_define
class SandboxSidecars:
    """The sidecars a sandbox declared at create, without their commands.

    Attributes:
        sidecars (list[SandboxSidecarCreate]):
        proxy_traffic_via_sidecar (str | Unset): The sidecar that carries the main container's outbound TCP/443 traffic.
            Left out when none.
    """

    sidecars: list[SandboxSidecarCreate]
    proxy_traffic_via_sidecar: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        sidecars = []
        for sidecars_item_data in self.sidecars:
            sidecars_item = sidecars_item_data.to_dict()
            sidecars.append(sidecars_item)

        proxy_traffic_via_sidecar = self.proxy_traffic_via_sidecar

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "sidecars": sidecars,
            }
        )
        if proxy_traffic_via_sidecar is not UNSET:
            field_dict["proxy_traffic_via_sidecar"] = proxy_traffic_via_sidecar

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.sandbox_sidecar_create import SandboxSidecarCreate  # noqa: PLC0415

        d = dict(src_dict)
        sidecars = []
        _sidecars = d.pop("sidecars")
        for sidecars_item_data in _sidecars:
            sidecars_item = SandboxSidecarCreate.from_dict(sidecars_item_data)

            sidecars.append(sidecars_item)

        proxy_traffic_via_sidecar = d.pop("proxy_traffic_via_sidecar", UNSET)

        sandbox_sidecars = cls(
            sidecars=sidecars,
            proxy_traffic_via_sidecar=proxy_traffic_via_sidecar,
        )

        sandbox_sidecars.additional_properties = d
        return sandbox_sidecars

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
