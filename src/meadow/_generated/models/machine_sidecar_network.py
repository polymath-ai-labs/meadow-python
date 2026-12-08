from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MachineSidecarNetwork")


@_attrs_define
class MachineSidecarNetwork:
    """A sidecar's egress rules: `block_all`, or allow lists that fit inside the
    machine's own `network`. Each host name must be one of the machine's or sit under
    one of its wildcards, and each range inside one of its ranges. A sidecar's egress
    is never open. Every sidecar can reach the main container.

        Attributes:
            block_all (bool | Unset): Block all egress outside the machine.
            allow_domains (list[str] | Unset): Host names the sidecar may reach on port 443, such as `api.example.com` or
                `*.example.com`.
            allow_cidrs (list[str] | Unset): Ranges the sidecar may reach.
    """

    block_all: bool | Unset = UNSET
    allow_domains: list[str] | Unset = UNSET
    allow_cidrs: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        block_all = self.block_all

        allow_domains: list[str] | Unset = UNSET
        if not isinstance(self.allow_domains, Unset):
            allow_domains = self.allow_domains

        allow_cidrs: list[str] | Unset = UNSET
        if not isinstance(self.allow_cidrs, Unset):
            allow_cidrs = self.allow_cidrs

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if block_all is not UNSET:
            field_dict["block_all"] = block_all
        if allow_domains is not UNSET:
            field_dict["allow_domains"] = allow_domains
        if allow_cidrs is not UNSET:
            field_dict["allow_cidrs"] = allow_cidrs

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        block_all = d.pop("block_all", UNSET)

        allow_domains = cast(list[str], d.pop("allow_domains", UNSET))

        allow_cidrs = cast(list[str], d.pop("allow_cidrs", UNSET))

        machine_sidecar_network = cls(
            block_all=block_all,
            allow_domains=allow_domains,
            allow_cidrs=allow_cidrs,
        )

        machine_sidecar_network.additional_properties = d
        return machine_sidecar_network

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
