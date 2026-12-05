from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="NetworkRules")


@_attrs_define
class NetworkRules:
    """Outbound network rules. With `block_all` false and the allow and deny lists
    empty, outbound traffic is open. `block_all` cannot be combined with the allow
    or deny lists. A deny entry wins over an allow entry.

        Attributes:
            block_all (bool | Unset): Block all outbound traffic. Default: False.
            allow_domains (list[str] | Unset): Allow outbound traffic only to these host names. Each may start with one
                wildcard label, such as `*.example.com`. IP addresses, ports, schemes,
                paths and wildcards elsewhere return 400. Use `allow_cidrs` for addresses.

                Meadow sends each entry to the provider as written, and the provider applies it.
                On Daytona and on Modal, `*.example.com` covers every subdomain and also
                `example.com` itself, and a plain name does not cover its subdomains.

                What an allowed name opens differs by provider. On Daytona it opens the
                name on ports 80, 443 and 22 (other ports not checked). On Modal it
                opens TLS on port 443 only, and plain HTTP on port 80 is refused. An
                `https://` URL that redirects to `http://` therefore works on Daytona
                and fails on Modal. Seen on both providers on 2026-11-27.
            allow_cidrs (list[str] | Unset): Allow outbound traffic only to these CIDR ranges, such as `203.0.113.0/24`.
            deny_domains (list[str] | Unset): Block outbound traffic to these host names. A deny entry wins over an allow
                entry; a provider that cannot make it win refuses a change with both. Left
                out when empty. Behind the feature flag `sandbox-network-rules-v2`: while it
                is off, a change that sends it returns 403 `feature_disabled`.
            deny_cidrs (list[str] | Unset): Block outbound traffic to these CIDR ranges. Left out when empty. Behind the
                feature flag `sandbox-network-rules-v2`.
            dns_servers (list[str] | Unset): On a sandbox: the DNS resolvers set at create with `network.dns_servers`.
                Left out when the create set none. `PATCH /v1/sandboxes/{sandbox_id}` does
                not take it (400) and keeps it.
            inbound_allow_cidrs (list[str] | Unset): On a sandbox: the IPv4 ranges that may connect to its ports, set at
                create
                with `network.inbound_allow_cidrs`. Left out when the create set none.
                `PATCH /v1/sandboxes/{sandbox_id}` does not take it (400) and keeps it.
    """

    block_all: bool | Unset = False
    allow_domains: list[str] | Unset = UNSET
    allow_cidrs: list[str] | Unset = UNSET
    deny_domains: list[str] | Unset = UNSET
    deny_cidrs: list[str] | Unset = UNSET
    dns_servers: list[str] | Unset = UNSET
    inbound_allow_cidrs: list[str] | Unset = UNSET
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

        deny_domains: list[str] | Unset = UNSET
        if not isinstance(self.deny_domains, Unset):
            deny_domains = self.deny_domains

        deny_cidrs: list[str] | Unset = UNSET
        if not isinstance(self.deny_cidrs, Unset):
            deny_cidrs = self.deny_cidrs

        dns_servers: list[str] | Unset = UNSET
        if not isinstance(self.dns_servers, Unset):
            dns_servers = self.dns_servers

        inbound_allow_cidrs: list[str] | Unset = UNSET
        if not isinstance(self.inbound_allow_cidrs, Unset):
            inbound_allow_cidrs = self.inbound_allow_cidrs

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if block_all is not UNSET:
            field_dict["block_all"] = block_all
        if allow_domains is not UNSET:
            field_dict["allow_domains"] = allow_domains
        if allow_cidrs is not UNSET:
            field_dict["allow_cidrs"] = allow_cidrs
        if deny_domains is not UNSET:
            field_dict["deny_domains"] = deny_domains
        if deny_cidrs is not UNSET:
            field_dict["deny_cidrs"] = deny_cidrs
        if dns_servers is not UNSET:
            field_dict["dns_servers"] = dns_servers
        if inbound_allow_cidrs is not UNSET:
            field_dict["inbound_allow_cidrs"] = inbound_allow_cidrs

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        block_all = d.pop("block_all", UNSET)

        allow_domains = cast(list[str], d.pop("allow_domains", UNSET))

        allow_cidrs = cast(list[str], d.pop("allow_cidrs", UNSET))

        deny_domains = cast(list[str], d.pop("deny_domains", UNSET))

        deny_cidrs = cast(list[str], d.pop("deny_cidrs", UNSET))

        dns_servers = cast(list[str], d.pop("dns_servers", UNSET))

        inbound_allow_cidrs = cast(list[str], d.pop("inbound_allow_cidrs", UNSET))

        network_rules = cls(
            block_all=block_all,
            allow_domains=allow_domains,
            allow_cidrs=allow_cidrs,
            deny_domains=deny_domains,
            deny_cidrs=deny_cidrs,
            dns_servers=dns_servers,
            inbound_allow_cidrs=inbound_allow_cidrs,
        )

        network_rules.additional_properties = d
        return network_rules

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
