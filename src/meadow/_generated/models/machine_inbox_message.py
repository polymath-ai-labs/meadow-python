from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.machine_inbox_message_metadata_object import MachineInboxMessageMetadataObject
from ..models.machine_inbox_message_metadata_status import MachineInboxMessageMetadataStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="MachineInboxMessage")


@_attrs_define
class MachineInboxMessage:
    """One message delivered to or queued in a machine's push inbox.

    Attributes:
        object_ (MachineInboxMessageMetadataObject): Always `machine_inbox_message`.
        id (str): Inbox message id (`msg_...`).
        machine_id (str): Target machine id.
        project_id (str): Project owning the machine.
        sender (str): Sender identifier.
        status (MachineInboxMessageMetadataStatus): Delivery and acknowledgment status.
        expires_at (datetime.datetime): When the message expires.
        created_at (datetime.datetime): When the message was created.
        body (Any): JSON payload delivered to the machine.
        channel (None | str | Unset): Source bus channel name when fanned out from a bus post, or null.
        delivered_at (datetime.datetime | None | Unset): When the file was written into `/run/meadow/inbox`, or null.
        acked_at (datetime.datetime | None | Unset): When the message was acknowledged, or null.
        replayed (bool | Unset): True when returned via idempotency deduplication.
    """

    object_: MachineInboxMessageMetadataObject
    id: str
    machine_id: str
    project_id: str
    sender: str
    status: MachineInboxMessageMetadataStatus
    expires_at: datetime.datetime
    created_at: datetime.datetime
    body: Any = _attrs_field(repr=False)
    channel: None | str | Unset = UNSET
    delivered_at: datetime.datetime | None | Unset = UNSET
    acked_at: datetime.datetime | None | Unset = UNSET
    replayed: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        id = self.id

        machine_id = self.machine_id

        project_id = self.project_id

        sender = self.sender

        status = self.status.value

        expires_at = self.expires_at.isoformat()

        created_at = self.created_at.isoformat()

        body = self.body

        channel: None | str | Unset
        if isinstance(self.channel, Unset):
            channel = UNSET
        else:
            channel = self.channel

        delivered_at: None | str | Unset
        if isinstance(self.delivered_at, Unset):
            delivered_at = UNSET
        elif isinstance(self.delivered_at, datetime.datetime):
            delivered_at = self.delivered_at.isoformat()
        else:
            delivered_at = self.delivered_at

        acked_at: None | str | Unset
        if isinstance(self.acked_at, Unset):
            acked_at = UNSET
        elif isinstance(self.acked_at, datetime.datetime):
            acked_at = self.acked_at.isoformat()
        else:
            acked_at = self.acked_at

        replayed = self.replayed

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "id": id,
                "machine_id": machine_id,
                "project_id": project_id,
                "sender": sender,
                "status": status,
                "expires_at": expires_at,
                "created_at": created_at,
                "body": body,
            }
        )
        if channel is not UNSET:
            field_dict["channel"] = channel
        if delivered_at is not UNSET:
            field_dict["delivered_at"] = delivered_at
        if acked_at is not UNSET:
            field_dict["acked_at"] = acked_at
        if replayed is not UNSET:
            field_dict["replayed"] = replayed

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        object_ = MachineInboxMessageMetadataObject(d.pop("object"))

        id = d.pop("id")

        machine_id = d.pop("machine_id")

        project_id = d.pop("project_id")

        sender = d.pop("sender")

        status = MachineInboxMessageMetadataStatus(d.pop("status"))

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        body = d.pop("body")

        def _parse_channel(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        channel = _parse_channel(d.pop("channel", UNSET))

        def _parse_delivered_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                delivered_at_type_0 = datetime.datetime.fromisoformat(data)

                return delivered_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        delivered_at = _parse_delivered_at(d.pop("delivered_at", UNSET))

        def _parse_acked_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                acked_at_type_0 = datetime.datetime.fromisoformat(data)

                return acked_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        acked_at = _parse_acked_at(d.pop("acked_at", UNSET))

        replayed = d.pop("replayed", UNSET)

        machine_inbox_message = cls(
            object_=object_,
            id=id,
            machine_id=machine_id,
            project_id=project_id,
            sender=sender,
            status=status,
            expires_at=expires_at,
            created_at=created_at,
            body=body,
            channel=channel,
            delivered_at=delivered_at,
            acked_at=acked_at,
            replayed=replayed,
        )

        machine_inbox_message.additional_properties = d
        return machine_inbox_message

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
