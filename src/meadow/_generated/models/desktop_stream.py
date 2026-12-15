from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.desktop_stream_kind import DesktopStreamKind
from ..models.desktop_stream_object import DesktopStreamObject
from ..types import UNSET, Unset

T = TypeVar("T", bound="DesktopStream")


@_attrs_define
class DesktopStream:
    """A short-lived link to a machine's live desktop. Treat it as a credential. `kind`
    says how the link reaches the desktop; Meadow may add kinds later, so read
    `kind` before using the other fields.

        Attributes:
            object_ (DesktopStreamObject):
            machine_id (str):
            provider (str): The provider that runs the machine.
            kind (DesktopStreamKind): How the link reaches the desktop.

                - `meadow_proxy`: Meadow carries the desktop (Daytona Linux v0 and macOS, E2B,
                  InstaBox Firecracker, Blaxel, Boat, and Agent 37 KVM VM). `url` opens
                  Meadow's viewer page; `websocket_url` and `ticket` serve a client of your own.
                  Active control sessions (`view_only: false`) fence agent desktop mutations
                  with 409 `desktop_human_in_control` across all API replicas until the
                  control session ends and the caller takes a fresh screenshot.
                - `novnc_page`: returned by Kernel and Munito. `url` opens the provider's
                  signed viewer page directly and does not redeem a Meadow proxy takeover lease.
                - `vnc_websocket`: returned by no provider now; `url` would be null and
                  `websocket_url` a provider's VNC WebSocket.
            bearer (bool): Always true. Anyone who holds `url`, or with `meadow_proxy` `ticket`, can watch and drive the
                desktop until `expires_at`, with no Meadow key. A `meadow_proxy` link opens one session only.
            url (None | str): Open it in a browser. With `novnc_page` the provider's hosted viewer page; with `meadow_proxy`
                Meadow's viewer page, whose fragment holds the ticket and expiry. Both connect at once and scale the screen to
                the window.
            websocket_url (str): The VNC protocol (RFB) over a WebSocket, for a custom RFB client. With `meadow_proxy` it
                holds no secret: send `ticket` as the first message, then speak RFB 3.8 with security type None. With
                `novnc_page` (Kernel and Munito), this field may be empty because the provider serves a hosted viewer page at
                `url`.
            expires_at (datetime.datetime): When the session ends. The provider (`novnc_page`) or Meadow (`meadow_proxy`)
                closes an open session then.
            view_only (bool): True when the link shows the desktop and sends no input. Enforced by the server, not by the
                page.
            ticket (None | str | Unset): With `meadow_proxy`, the single-use ticket (`mdw_dsk_...`) to send as the first
                WebSocket message to `websocket_url`, within 5 seconds and 60 seconds of this
                answer. Null with other kinds. Meadow stores only its hash.
    """

    object_: DesktopStreamObject
    machine_id: str
    provider: str
    kind: DesktopStreamKind
    bearer: bool
    url: None | str = _attrs_field(repr=False)
    websocket_url: str = _attrs_field(repr=False)
    expires_at: datetime.datetime
    view_only: bool
    ticket: None | str | Unset = _attrs_field(default=UNSET, repr=False)
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        machine_id = self.machine_id

        provider = self.provider

        kind = self.kind.value

        bearer = self.bearer

        url: None | str
        url = self.url

        websocket_url = self.websocket_url

        expires_at = self.expires_at.isoformat()

        view_only = self.view_only

        ticket: None | str | Unset
        if isinstance(self.ticket, Unset):
            ticket = UNSET
        else:
            ticket = self.ticket

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "machine_id": machine_id,
                "provider": provider,
                "kind": kind,
                "bearer": bearer,
                "url": url,
                "websocket_url": websocket_url,
                "expires_at": expires_at,
                "view_only": view_only,
            }
        )
        if ticket is not UNSET:
            field_dict["ticket"] = ticket

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        object_ = DesktopStreamObject(d.pop("object"))

        machine_id = d.pop("machine_id")

        provider = d.pop("provider")

        kind = DesktopStreamKind(d.pop("kind"))

        bearer = d.pop("bearer")

        def _parse_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        url = _parse_url(d.pop("url"))

        websocket_url = d.pop("websocket_url")

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        view_only = d.pop("view_only")

        def _parse_ticket(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ticket = _parse_ticket(d.pop("ticket", UNSET))

        desktop_stream = cls(
            object_=object_,
            machine_id=machine_id,
            provider=provider,
            kind=kind,
            bearer=bearer,
            url=url,
            websocket_url=websocket_url,
            expires_at=expires_at,
            view_only=view_only,
            ticket=ticket,
        )

        desktop_stream.additional_properties = d
        return desktop_stream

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
