from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SandboxCreateNetwork")


@_attrs_define
class SandboxCreateNetwork:
    """Outbound network rules. Left out, outbound traffic is open. `block_all`
    cannot be combined with the allow lists. On Modal `block_all` also blocks
    inbound connections, so Modal is skipped for `block_all` with `ports` or
    `ssh: true`. Daytona cannot combine
    `allow_domains` with `allow_cidrs`, takes at most 10 `allow_cidrs` entries
    and 100 `allow_domains` entries, and takes IPv4 ranges only. It is skipped
    for a request outside those limits. The rules can be replaced later with
    `PATCH /v1/sandboxes/{sandbox_id}`. On Modal that works only for a sandbox
    created with `allow_domains` or `allow_cidrs`: see that operation.

        Attributes:
            block_all (bool | Unset): Block all outbound traffic. Default: False.
            allow_domains (list[str] | Unset): Allow outbound traffic only to these host names. Each may start with one
                wildcard label, such as `*.example.com`. IP addresses, ports, schemes,
                paths and wildcards elsewhere return 400. Use `allow_cidrs` for addresses.

                Meadow sends each entry to the vendor as written, and the vendor applies it.
                On Daytona and on Modal, `*.example.com` covers every subdomain and also
                `example.com` itself, and a plain name does not cover its subdomains.

                What an allowed name opens differs by vendor. On Daytona it opens the
                name on ports 80, 443 and 22 (other ports not checked). On Modal it
                opens TLS on port 443 only, and plain HTTP on port 80 is refused. An
                `https://` URL that redirects to `http://` therefore works on Daytona
                and fails on Modal. Seen on both vendors on 2026-11-27.
            allow_cidrs (list[str] | Unset): Allow outbound traffic only to these CIDR ranges, such as `203.0.113.0/24`.
    """

    block_all: bool | Unset = False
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

        sandbox_create_network = cls(
            block_all=block_all,
            allow_domains=allow_domains,
            allow_cidrs=allow_cidrs,
        )

        sandbox_create_network.additional_properties = d
        return sandbox_create_network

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
