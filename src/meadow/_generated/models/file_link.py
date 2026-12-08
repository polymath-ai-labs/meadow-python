from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.file_link_method import FileLinkMethod
from ..models.file_link_mode import FileLinkMode
from ..models.file_link_object import FileLinkObject
from ..models.file_link_operation import FileLinkOperation
from ..types import UNSET, Unset

T = TypeVar("T", bound="FileLink")


@_attrs_define
class FileLink:
    """A signed link to one file in a machine. Treat it as a credential.

    Attributes:
        object_ (FileLinkObject): Always `file_link`.
        machine_id (str): The machine.
        mode (FileLinkMode): `proxy`: Meadow carries the bytes and checks the key on use. `direct`: the provider's own
            link.
        method (FileLinkMethod): The HTTP method to send to `url`.
        url (str): Where to send the request.
        path (str): The canonical path the link opens.
        operation (FileLinkOperation): What the link does.
        max_bytes (int | None): The byte cap Meadow or the provider enforces. Null for a direct link whose provider
            enforces none.
        expires_at (datetime.datetime): When an unused link stops working. A proxy transfer in progress stops then too.
        survives_key_revocation (bool): True for a direct link: revoking the Meadow key does not end it before
            `expires_at`.
        direct_refused_reason (None | str): Set when you asked for `direct: true` and got a proxy link: why the
            provider's link could not be used.
        ticket (str | Unset): With `mode: proxy`, the single-use ticket (`mdw_ftx_...`) to send in the header named by
            `header`. Shown only here.
        header (str | Unset): With `mode: proxy`, the header that carries `ticket`: `X-Meadow-Transfer-Ticket`.
    """

    object_: FileLinkObject
    machine_id: str
    mode: FileLinkMode
    method: FileLinkMethod
    url: str = _attrs_field(repr=False)
    path: str
    operation: FileLinkOperation
    max_bytes: int | None
    expires_at: datetime.datetime
    survives_key_revocation: bool
    direct_refused_reason: None | str
    ticket: str | Unset = _attrs_field(default=UNSET, repr=False)
    header: str | Unset = _attrs_field(default=UNSET, repr=False)
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        machine_id = self.machine_id

        mode = self.mode.value

        method = self.method.value

        url = self.url

        path = self.path

        operation = self.operation.value

        max_bytes: int | None
        max_bytes = self.max_bytes

        expires_at = self.expires_at.isoformat()

        survives_key_revocation = self.survives_key_revocation

        direct_refused_reason: None | str
        direct_refused_reason = self.direct_refused_reason

        ticket = self.ticket

        header = self.header

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "machine_id": machine_id,
                "mode": mode,
                "method": method,
                "url": url,
                "path": path,
                "operation": operation,
                "max_bytes": max_bytes,
                "expires_at": expires_at,
                "survives_key_revocation": survives_key_revocation,
                "direct_refused_reason": direct_refused_reason,
            }
        )
        if ticket is not UNSET:
            field_dict["ticket"] = ticket
        if header is not UNSET:
            field_dict["header"] = header

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        object_ = FileLinkObject(d.pop("object"))

        machine_id = d.pop("machine_id")

        mode = FileLinkMode(d.pop("mode"))

        method = FileLinkMethod(d.pop("method"))

        url = d.pop("url")

        path = d.pop("path")

        operation = FileLinkOperation(d.pop("operation"))

        def _parse_max_bytes(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        max_bytes = _parse_max_bytes(d.pop("max_bytes"))

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        survives_key_revocation = d.pop("survives_key_revocation")

        def _parse_direct_refused_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        direct_refused_reason = _parse_direct_refused_reason(d.pop("direct_refused_reason"))

        ticket = d.pop("ticket", UNSET)

        header = d.pop("header", UNSET)

        file_link = cls(
            object_=object_,
            machine_id=machine_id,
            mode=mode,
            method=method,
            url=url,
            path=path,
            operation=operation,
            max_bytes=max_bytes,
            expires_at=expires_at,
            survives_key_revocation=survives_key_revocation,
            direct_refused_reason=direct_refused_reason,
            ticket=ticket,
            header=header,
        )

        file_link.additional_properties = d
        return file_link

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
