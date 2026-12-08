from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.port_access_headers import PortAccessHeaders


T = TypeVar("T", bound="PortAccess")


@_attrs_define
class PortAccess:
    """How to reach one port of a machine. Treat it as a credential.

    Attributes:
        port (int): The port inside the machine.
        url (str): The address on the provider's network. Send HTTP requests here.
        headers (PortAccessHeaders | Unset): Send these with every request to `url`. Empty when the provider needs none.
        expires_at (datetime.datetime | None | Unset): When the URL and headers stop working. Null when the provider
            gives no expiry.
        public (bool | Unset): True when anyone with `url` reaches the port with no header: set only by `publishPort`.
    """

    port: int
    url: str = _attrs_field(repr=False)
    headers: PortAccessHeaders | Unset = _attrs_field(default=UNSET, repr=False)
    expires_at: datetime.datetime | None | Unset = UNSET
    public: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        port = self.port

        url = self.url

        headers: dict[str, Any] | Unset = UNSET
        if not isinstance(self.headers, Unset):
            headers = self.headers.to_dict()

        expires_at: None | str | Unset
        if isinstance(self.expires_at, Unset):
            expires_at = UNSET
        elif isinstance(self.expires_at, datetime.datetime):
            expires_at = self.expires_at.isoformat()
        else:
            expires_at = self.expires_at

        public = self.public

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "port": port,
                "url": url,
            }
        )
        if headers is not UNSET:
            field_dict["headers"] = headers
        if expires_at is not UNSET:
            field_dict["expires_at"] = expires_at
        if public is not UNSET:
            field_dict["public"] = public

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.port_access_headers import PortAccessHeaders  # noqa: PLC0415

        d = dict(src_dict)
        port = d.pop("port")

        url = d.pop("url")

        _headers = d.pop("headers", UNSET)
        headers: PortAccessHeaders | Unset
        if isinstance(_headers, Unset):
            headers = UNSET
        else:
            headers = PortAccessHeaders.from_dict(_headers)

        def _parse_expires_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expires_at_type_0 = datetime.datetime.fromisoformat(data)

                return expires_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        expires_at = _parse_expires_at(d.pop("expires_at", UNSET))

        public = d.pop("public", UNSET)

        port_access = cls(
            port=port,
            url=url,
            headers=headers,
            expires_at=expires_at,
            public=public,
        )

        port_access.additional_properties = d
        return port_access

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
