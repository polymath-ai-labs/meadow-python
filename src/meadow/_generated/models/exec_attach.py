from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.exec_attach_mode import ExecAttachMode
from ..models.exec_attach_object import ExecAttachObject

T = TypeVar("T", bound="ExecAttach")


@_attrs_define
class ExecAttach:
    """A single-use ticket to attach to an interactive terminal. Treat it as a credential.

    Attributes:
        object_ (ExecAttachObject):
        machine_id (str):
        exec_id (str):
        mode (ExecAttachMode): `write` may type and resize; `read` only receives output.
        websocket_url (str): The WebSocket to open. Send `ticket` as its first message.
        ticket (str): Single use, starts with `mdw_pty_`. Send it as the first WebSocket message within 5 seconds.
        ticket_expires_at (datetime.datetime): When an unused ticket stops working, 60 seconds after it was issued.
        expires_at (datetime.datetime): When a session opened with the ticket ends, at most 3300 seconds after it was
            issued.
    """

    object_: ExecAttachObject
    machine_id: str
    exec_id: str
    mode: ExecAttachMode
    websocket_url: str = _attrs_field(repr=False)
    ticket: str = _attrs_field(repr=False)
    ticket_expires_at: datetime.datetime
    expires_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        machine_id = self.machine_id

        exec_id = self.exec_id

        mode = self.mode.value

        websocket_url = self.websocket_url

        ticket = self.ticket

        ticket_expires_at = self.ticket_expires_at.isoformat()

        expires_at = self.expires_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "machine_id": machine_id,
                "exec_id": exec_id,
                "mode": mode,
                "websocket_url": websocket_url,
                "ticket": ticket,
                "ticket_expires_at": ticket_expires_at,
                "expires_at": expires_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        object_ = ExecAttachObject(d.pop("object"))

        machine_id = d.pop("machine_id")

        exec_id = d.pop("exec_id")

        mode = ExecAttachMode(d.pop("mode"))

        websocket_url = d.pop("websocket_url")

        ticket = d.pop("ticket")

        ticket_expires_at = datetime.datetime.fromisoformat(d.pop("ticket_expires_at"))

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        exec_attach = cls(
            object_=object_,
            machine_id=machine_id,
            exec_id=exec_id,
            mode=mode,
            websocket_url=websocket_url,
            ticket=ticket,
            ticket_expires_at=ticket_expires_at,
            expires_at=expires_at,
        )

        exec_attach.additional_properties = d
        return exec_attach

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
