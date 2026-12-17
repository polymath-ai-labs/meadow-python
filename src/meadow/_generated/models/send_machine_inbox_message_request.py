from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SendMachineInboxMessageRequest")


@_attrs_define
class SendMachineInboxMessageRequest:
    """Request body for `POST /v1/machines/{machine_id}/inbox`.

    Attributes:
        body (Any): Arbitrary JSON payload (at most 64 KiB serialized). Written to `/run/meadow/inbox/<id>.json` and
            never executed as a command.
        sender (str | Unset): Optional sender identifier. Defaults to the caller key or user id.
        idempotency_key (str | Unset): Optional per-machine deduplication key (may also be sent in the `Idempotency-Key`
            header).
        ttl_seconds (int | Unset): Message time to live in seconds (60 to 604800, default 86400).
    """

    body: Any = _attrs_field(repr=False)
    sender: str | Unset = UNSET
    idempotency_key: str | Unset = UNSET
    ttl_seconds: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        body = self.body

        sender = self.sender

        idempotency_key = self.idempotency_key

        ttl_seconds = self.ttl_seconds

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "body": body,
            }
        )
        if sender is not UNSET:
            field_dict["sender"] = sender
        if idempotency_key is not UNSET:
            field_dict["idempotency_key"] = idempotency_key
        if ttl_seconds is not UNSET:
            field_dict["ttl_seconds"] = ttl_seconds

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        body = d.pop("body")

        sender = d.pop("sender", UNSET)

        idempotency_key = d.pop("idempotency_key", UNSET)

        ttl_seconds = d.pop("ttl_seconds", UNSET)

        send_machine_inbox_message_request = cls(
            body=body,
            sender=sender,
            idempotency_key=idempotency_key,
            ttl_seconds=ttl_seconds,
        )

        return send_machine_inbox_message_request
