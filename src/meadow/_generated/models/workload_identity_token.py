from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="WorkloadIdentityToken")


@_attrs_define
class WorkloadIdentityToken:
    """
    Attributes:
        name (str): The token's name in the sandbox. Unique in the create.
        audience (str): The token's audience. Must equal an `audience` of the key's `allowed_workload_identities`
            exactly.
        target_hosts (list[str]): The HTTPS hosts the token may be sent to. Each must be on the key's entry for the
            audience.
        ttl_seconds (int): How long the token lives. At most the entry's `max_ttl_seconds`.
    """

    name: str
    audience: str
    target_hosts: list[str]
    ttl_seconds: int

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        audience = self.audience

        target_hosts = self.target_hosts

        ttl_seconds = self.ttl_seconds

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "audience": audience,
                "target_hosts": target_hosts,
                "ttl_seconds": ttl_seconds,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        audience = d.pop("audience")

        target_hosts = cast(list[str], d.pop("target_hosts"))

        ttl_seconds = d.pop("ttl_seconds")

        workload_identity_token = cls(
            name=name,
            audience=audience,
            target_hosts=target_hosts,
            ttl_seconds=ttl_seconds,
        )

        return workload_identity_token
