from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="SshAccessRequest")


@_attrs_define
class SshAccessRequest:
    """Optional SSH access options.

    Attributes:
        ttl_seconds (int | Unset): How long the credential lasts. Needs the feature flag `sandbox-ssh-providers`;
            without it this field returns 403 `feature_disabled`. The provider may cap it
            lower (15 minutes on Daytona macOS, an hour on InstaBox), and no credential
            outlives the machine. Leave it out for the provider's default.
    """

    ttl_seconds: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        ttl_seconds = self.ttl_seconds

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if ttl_seconds is not UNSET:
            field_dict["ttl_seconds"] = ttl_seconds

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        ttl_seconds = d.pop("ttl_seconds", UNSET)

        ssh_access_request = cls(
            ttl_seconds=ttl_seconds,
        )

        return ssh_access_request
