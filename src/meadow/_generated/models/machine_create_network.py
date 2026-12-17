from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MachineCreateNetwork")


@_attrs_define
class MachineCreateNetwork:
    """Outbound network rules. Left out, outbound traffic is open. `block_all`
    cannot be combined with the allow lists. On Modal `block_all` also blocks
    inbound connections, so Modal is skipped for `block_all` with `ports` or
    `ssh: true`. Daytona cannot combine
    `allow_domains` with `allow_cidrs`, takes at most 10 `allow_cidrs` entries
    and 100 `allow_domains` entries, and takes IPv4 ranges only. It is skipped
    for a request outside those limits. The rules can be replaced later with
    `PATCH /v1/machines/{machine_id}`. On Modal that works only for a machine
    created with `allow_domains` or `allow_cidrs`: see that operation.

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
            deny_domains (list[str] | Unset): Block outbound traffic to these host names, in the form `allow_domains`
                takes. A deny entry wins over an allow entry. A provider that cannot make
                it win refuses a request with both an allow list and a deny list. At most
                100 entries with `deny_cidrs`. Cannot be combined with `block_all`.
                Prime Intellect and Blaxel enforce it; Blaxel at create only. Every other
                provider is skipped with reason `unsupported`. Behind the feature flag
                `sandbox-network-rules-v2`, off by default: while it is off, sending it
                returns 403 `feature_disabled`.
            deny_cidrs (list[str] | Unset): Block outbound traffic to these CIDR ranges, such as `198.51.100.0/24`. A
                deny entry wins over an allow entry, as for `deny_domains`. Vercel, E2B and
                Prime Intellect enforce it; every other provider is skipped with reason
                `unsupported`. Behind the feature flag `sandbox-network-rules-v2`.
            dns_servers (list[str] | Unset): The DNS resolvers the machine uses, as IP addresses such as `1.1.1.1`. At
                most 4. Private, loopback, shared, link-local and metadata addresses
                (such as `169.254.169.254`) return 400. Set at create only: `PATCH
                /v1/machines/{machine_id}` keeps it. E2B sets it; every other provider is
                skipped with reason `unsupported`. Behind the feature flag
                `sandbox-network-rules-v2`.
            inbound_allow_cidrs (list[str] | Unset): Only these IPv4 ranges may connect to the machine's ports, such as
                `["203.0.113.0/24"]`. At most 20 entries. An empty list returns 400; send
                `["0.0.0.0/0"]` to allow every address. Modal enforces it on the port links
                `POST /v1/machines/{machine_id}/ports/{port}` returns. Boat applies it to
                direct connections and to its HTTPS port links, new WebSocket handshakes
                included. Boat takes public IPv4 ranges only: a private or reserved range,
                such as `203.0.113.0/24`, or `0.0.0.0/0` leaves Boat out with reason
                `unsupported`. Meadow serves a Boat machine, gives out a port link and
                publishes a port only while Boat shows the list in effect on both paths, at
                create, fork and resume. A Boat machine with it has no desktop. Boat takes it
                only while `sandbox-network-rules-v2` is on for the account. On Boat, a
                `PATCH` that Boat saved and has not confirmed returns 502, and the machine
                shows the new rules. A create with it
                leaves out every other provider with reason `missing_capability`. Modal
                refuses it with `ssh` (Modal's SSH tunnel is not covered) and with
                `block_all` unless the account has live network rules. `PATCH
                /v1/machines/{machine_id}` does not take it and keeps the list. Behind the
                feature flag `modal-inbound-cidrs`, off by default: while it is off, a create
                or route dry run that sends it returns 403 `feature_disabled`.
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

        machine_create_network = cls(
            block_all=block_all,
            allow_domains=allow_domains,
            allow_cidrs=allow_cidrs,
            deny_domains=deny_domains,
            deny_cidrs=deny_cidrs,
            dns_servers=dns_servers,
            inbound_allow_cidrs=inbound_allow_cidrs,
        )

        machine_create_network.additional_properties = d
        return machine_create_network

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
