from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.desktop_stream_kind import DesktopStreamKind
from ..models.desktop_stream_object import DesktopStreamObject

T = TypeVar("T", bound="DesktopStream")


@_attrs_define
class DesktopStream:
    """A short-lived link to a sandbox's live desktop. It is a bearer link: treat it as
    a credential. `kind` says how the link reaches the desktop; Meadow may add kinds
    later, such as a WebSocket through Meadow, so read `kind` before using the other
    fields.

        Attributes:
            object_ (DesktopStreamObject):
            sandbox_id (str):
            provider (str): The provider that runs the sandbox and signed the link.
            kind (DesktopStreamKind): How the link reaches the desktop. Both go straight to the provider, which checks
                the token in them; Meadow is not in the path.

                - `novnc_page`: `url` opens the provider's noVNC page (Daytona Linux).
                - `vnc_websocket`: there is no page and `url` is null; connect a VNC client
                  such as noVNC to `websocket_url` (Daytona macOS).
            bearer (bool): Always true. Anyone who holds `url` or `websocket_url` can watch and drive the desktop until
                `expires_at`, with no Meadow key.
            url (None | str): With `kind` `novnc_page`, open it in a browser: the provider's noVNC page connects at once and
                scales the screen to the window. Null with `vnc_websocket`.
            websocket_url (str): The VNC protocol (RFB) over a WebSocket, for a VNC client of your own, such as noVNC in
                your page. The VNC server asks for no password.
            expires_at (datetime.datetime): When the provider ends the link. A session opened with it closes then too.
            view_only (bool): True when the link shows the desktop and sends no input. Meadow enforces it in the sandbox,
                not in the page.
    """

    object_: DesktopStreamObject
    sandbox_id: str
    provider: str
    kind: DesktopStreamKind
    bearer: bool
    url: None | str = _attrs_field(repr=False)
    websocket_url: str = _attrs_field(repr=False)
    expires_at: datetime.datetime
    view_only: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        sandbox_id = self.sandbox_id

        provider = self.provider

        kind = self.kind.value

        bearer = self.bearer

        url: None | str
        url = self.url

        websocket_url = self.websocket_url

        expires_at = self.expires_at.isoformat()

        view_only = self.view_only

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "sandbox_id": sandbox_id,
                "provider": provider,
                "kind": kind,
                "bearer": bearer,
                "url": url,
                "websocket_url": websocket_url,
                "expires_at": expires_at,
                "view_only": view_only,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        object_ = DesktopStreamObject(d.pop("object"))

        sandbox_id = d.pop("sandbox_id")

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

        desktop_stream = cls(
            object_=object_,
            sandbox_id=sandbox_id,
            provider=provider,
            kind=kind,
            bearer=bearer,
            url=url,
            websocket_url=websocket_url,
            expires_at=expires_at,
            view_only=view_only,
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
