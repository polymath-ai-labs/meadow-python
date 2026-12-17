from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.bus_message_object import BusMessageObject

T = TypeVar("T", bound="BusMessage")


@_attrs_define
class BusMessage:
    """One message posted to a project-scoped bus channel.

    Attributes:
        object_ (BusMessageObject): Always `bus_message`.
        id (str): Bus message id (`bmsg_...`).
        channel (str): Channel slug.
        channel_id (str): Channel id.
        project_id (str): Project owning the channel.
        sender (str): Sender identifier.
        mentions (list[str]): Parsed mention tokens (without leading `@`).
        body (str): Message text.
        delivered_machine_ids (list[str]): Machines that received a file during this post. Empty on retries and channel
            history reads.
        created_at (datetime.datetime): When the message was posted.
        expires_at (datetime.datetime): When the message expires.
    """

    object_: BusMessageObject
    id: str
    channel: str
    channel_id: str
    project_id: str
    sender: str
    mentions: list[str]
    body: str = _attrs_field(repr=False)
    delivered_machine_ids: list[str]
    created_at: datetime.datetime
    expires_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        id = self.id

        channel = self.channel

        channel_id = self.channel_id

        project_id = self.project_id

        sender = self.sender

        mentions = self.mentions

        body = self.body

        delivered_machine_ids = self.delivered_machine_ids

        created_at = self.created_at.isoformat()

        expires_at = self.expires_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "id": id,
                "channel": channel,
                "channel_id": channel_id,
                "project_id": project_id,
                "sender": sender,
                "mentions": mentions,
                "body": body,
                "delivered_machine_ids": delivered_machine_ids,
                "created_at": created_at,
                "expires_at": expires_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        object_ = BusMessageObject(d.pop("object"))

        id = d.pop("id")

        channel = d.pop("channel")

        channel_id = d.pop("channel_id")

        project_id = d.pop("project_id")

        sender = d.pop("sender")

        mentions = cast(list[str], d.pop("mentions"))

        body = d.pop("body")

        delivered_machine_ids = cast(list[str], d.pop("delivered_machine_ids"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        bus_message = cls(
            object_=object_,
            id=id,
            channel=channel,
            channel_id=channel_id,
            project_id=project_id,
            sender=sender,
            mentions=mentions,
            body=body,
            delivered_machine_ids=delivered_machine_ids,
            created_at=created_at,
            expires_at=expires_at,
        )

        bus_message.additional_properties = d
        return bus_message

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
