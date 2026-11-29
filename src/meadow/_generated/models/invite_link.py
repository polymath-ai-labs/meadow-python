from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.invite_link_object import InviteLinkObject
from ..models.invite_link_role import InviteLinkRole

T = TypeVar("T", bound="InviteLink")


@_attrs_define
class InviteLink:
    """
    Attributes:
        object_ (InviteLinkObject):
        account_name (str): The name of the account the invite joins.
        role (InviteLinkRole): The role the person gets.
        email (str): The invited address with all but its first letter hidden, as `a***@example.com`.
        expires_at (datetime.datetime): When the invite stops working.
    """

    object_: InviteLinkObject
    account_name: str
    role: InviteLinkRole
    email: str
    expires_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        account_name = self.account_name

        role = self.role.value

        email = self.email

        expires_at = self.expires_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "account_name": account_name,
                "role": role,
                "email": email,
                "expires_at": expires_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        object_ = InviteLinkObject(d.pop("object"))

        account_name = d.pop("account_name")

        role = InviteLinkRole(d.pop("role"))

        email = d.pop("email")

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        invite_link = cls(
            object_=object_,
            account_name=account_name,
            role=role,
            email=email,
            expires_at=expires_at,
        )

        invite_link.additional_properties = d
        return invite_link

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
