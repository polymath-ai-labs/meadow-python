from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="WorkloadIdentityAudienceGrant")


@_attrs_define
class WorkloadIdentityAudienceGrant:
    """
    Attributes:
        audience (str): An exact audience, with no `*`: a create must send the same string.
        target_hosts (list[str]): Exact lowercase HTTPS host names a token for this audience may be sent to. No
            wildcard, address or port.
        max_ttl_seconds (int): The longest lifetime a token for this audience may have.
    """

    audience: str
    target_hosts: list[str]
    max_ttl_seconds: int

    def to_dict(self) -> dict[str, Any]:
        audience = self.audience

        target_hosts = self.target_hosts

        max_ttl_seconds = self.max_ttl_seconds

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "audience": audience,
                "target_hosts": target_hosts,
                "max_ttl_seconds": max_ttl_seconds,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        audience = d.pop("audience")

        target_hosts = cast(list[str], d.pop("target_hosts"))

        max_ttl_seconds = d.pop("max_ttl_seconds")

        workload_identity_audience_grant = cls(
            audience=audience,
            target_hosts=target_hosts,
            max_ttl_seconds=max_ttl_seconds,
        )

        return workload_identity_audience_grant
