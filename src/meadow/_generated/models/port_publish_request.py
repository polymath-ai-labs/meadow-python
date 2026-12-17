from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.port_publish_request_ttl import PortPublishRequestTtl
from ..types import UNSET, Unset

T = TypeVar("T", bound="PortPublishRequest")


@_attrs_define
class PortPublishRequest:
    """Make a port public. See `publishPort`.

    Attributes:
        public (bool): Must be true. For a private link, use `GET` on the same path.
        ttl (PortPublishRequestTtl | Unset): Set `machine` to match a finite machine's remaining lifetime, from 60 to
            86400 seconds. Daytona and always-on machines refuse this mode. Cannot be combined with `ttl_seconds`.
        ttl_seconds (int | Unset): End the public access after this many seconds (clamped to the machine's remaining
            lifetime on finite machines). Cannot be combined with `ttl`. A provider that cannot end it early returns 400
            `unsupported`.
        cors_origins (list[str] | Unset): Browser origins, such as `https://app.example.com`, allowed to read responses
            across origins. No path and no wildcard. A provider that cannot set them returns 400 `unsupported`.
    """

    public: bool
    ttl: PortPublishRequestTtl | Unset = UNSET
    ttl_seconds: int | Unset = UNSET
    cors_origins: list[str] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        public = self.public

        ttl: str | Unset = UNSET
        if not isinstance(self.ttl, Unset):
            ttl = self.ttl.value

        ttl_seconds = self.ttl_seconds

        cors_origins: list[str] | Unset = UNSET
        if not isinstance(self.cors_origins, Unset):
            cors_origins = self.cors_origins

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "public": public,
            }
        )
        if ttl is not UNSET:
            field_dict["ttl"] = ttl
        if ttl_seconds is not UNSET:
            field_dict["ttl_seconds"] = ttl_seconds
        if cors_origins is not UNSET:
            field_dict["cors_origins"] = cors_origins

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        public = d.pop("public")

        _ttl = d.pop("ttl", UNSET)
        ttl: PortPublishRequestTtl | Unset
        if isinstance(_ttl, Unset):
            ttl = UNSET
        else:
            ttl = PortPublishRequestTtl(_ttl)

        ttl_seconds = d.pop("ttl_seconds", UNSET)

        cors_origins = cast(list[str], d.pop("cors_origins", UNSET))

        port_publish_request = cls(
            public=public,
            ttl=ttl,
            ttl_seconds=ttl_seconds,
            cors_origins=cors_origins,
        )

        return port_publish_request
