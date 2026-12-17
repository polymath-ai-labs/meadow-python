from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.role import Role

T = TypeVar("T", bound="Member")


@_attrs_define
class Member:
    """
    Attributes:
        user_id (str):
        email (str):
        role (Role): A person's role in the account. `owner`: everything, and people. `admin`:
            everything except people. `member`: changing keys without the `admin` scope that
            they minted, stopping machines, deleting images, and every read, every key
            included. `viewer` (shown as
            Read-only): every read. The dashboard labels `viewer` "Read-only".
        created_at (datetime.datetime): When the person joined the account.
        invited_by (None | str): The user id of the person who sent the invite. Null for the first owner.
        last_seen_at (datetime.datetime): Last activity in this account, recorded at most every 5 minutes.
    """

    user_id: str
    email: str
    role: Role
    created_at: datetime.datetime
    invited_by: None | str
    last_seen_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        user_id = self.user_id

        email = self.email

        role = self.role.value

        created_at = self.created_at.isoformat()

        invited_by: None | str
        invited_by = self.invited_by

        last_seen_at = self.last_seen_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "user_id": user_id,
                "email": email,
                "role": role,
                "created_at": created_at,
                "invited_by": invited_by,
                "last_seen_at": last_seen_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        user_id = d.pop("user_id")

        email = d.pop("email")

        role = Role(d.pop("role"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        def _parse_invited_by(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        invited_by = _parse_invited_by(d.pop("invited_by"))

        last_seen_at = datetime.datetime.fromisoformat(d.pop("last_seen_at"))

        member = cls(
            user_id=user_id,
            email=email,
            role=role,
            created_at=created_at,
            invited_by=invited_by,
            last_seen_at=last_seen_at,
        )

        member.additional_properties = d
        return member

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
