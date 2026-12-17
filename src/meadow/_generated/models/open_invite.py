from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.role import Role

T = TypeVar("T", bound="OpenInvite")


@_attrs_define
class OpenInvite:
    """
    Attributes:
        invite_id (str): The invite's id. The invite link carries the same value.
        account_id (str): The account this invite joins.
        account_name (str): The name of the account the invite joins.
        role (Role): A person's role in the account. `owner`: everything, and people. `admin`:
            everything except people. `member`: changing keys without the `admin` scope that
            they minted, stopping machines, deleting images, and every read, every key
            included. `viewer` (shown as
            Read-only): every read. The dashboard labels `viewer` "Read-only".
        invited_by_email (None | str): The email of the person who sent the invite. Null for an invite the Meadow team
            made, or when that person is gone.
        expires_at (datetime.datetime): When the invite stops working.
    """

    invite_id: str
    account_id: str
    account_name: str
    role: Role
    invited_by_email: None | str
    expires_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        invite_id = self.invite_id

        account_id = self.account_id

        account_name = self.account_name

        role = self.role.value

        invited_by_email: None | str
        invited_by_email = self.invited_by_email

        expires_at = self.expires_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "invite_id": invite_id,
                "account_id": account_id,
                "account_name": account_name,
                "role": role,
                "invited_by_email": invited_by_email,
                "expires_at": expires_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        invite_id = d.pop("invite_id")

        account_id = d.pop("account_id")

        account_name = d.pop("account_name")

        role = Role(d.pop("role"))

        def _parse_invited_by_email(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        invited_by_email = _parse_invited_by_email(d.pop("invited_by_email"))

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        open_invite = cls(
            invite_id=invite_id,
            account_id=account_id,
            account_name=account_name,
            role=role,
            invited_by_email=invited_by_email,
            expires_at=expires_at,
        )

        open_invite.additional_properties = d
        return open_invite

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
