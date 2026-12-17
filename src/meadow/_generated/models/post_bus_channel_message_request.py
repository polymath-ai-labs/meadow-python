from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PostBusChannelMessageRequest")


@_attrs_define
class PostBusChannelMessageRequest:
    """Request body for `POST /v1/bus/channels/{channel}/messages`.

    Attributes:
        body (str): Message text (at most 64 KiB). Supports `@<machine-name>`, `@<machine-id>`, and `@here` mentions.
        sender (str | Unset): Optional sender identifier. Defaults to the caller key or user id.
        ttl_seconds (int | Unset): Message time to live in seconds (60 to 604800, default 86400).
    """

    body: str = _attrs_field(repr=False)
    sender: str | Unset = UNSET
    ttl_seconds: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        body = self.body

        sender = self.sender

        ttl_seconds = self.ttl_seconds

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "body": body,
            }
        )
        if sender is not UNSET:
            field_dict["sender"] = sender
        if ttl_seconds is not UNSET:
            field_dict["ttl_seconds"] = ttl_seconds

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        body = d.pop("body")

        sender = d.pop("sender", UNSET)

        ttl_seconds = d.pop("ttl_seconds", UNSET)

        post_bus_channel_message_request = cls(
            body=body,
            sender=sender,
            ttl_seconds=ttl_seconds,
        )

        return post_bus_channel_message_request
