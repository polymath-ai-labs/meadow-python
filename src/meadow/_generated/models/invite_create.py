from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.role import Role

T = TypeVar("T", bound="InviteCreate")


@_attrs_define
class InviteCreate:
    """
    Attributes:
        email (str):
        role (Role): A person's role in the account. `owner`: everything, and people. `admin`:
            everything except people. `member`: changing keys without the `admin` scope that
            they minted, stopping sandboxes, deleting images, and every read, every key
            included. `viewer` (shown as
            Read-only): every read. The dashboard labels `viewer` "Read-only".
    """

    email: str
    role: Role

    def to_dict(self) -> dict[str, Any]:
        email = self.email

        role = self.role.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "email": email,
                "role": role,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        email = d.pop("email")

        role = Role(d.pop("role"))

        invite_create = cls(
            email=email,
            role=role,
        )

        return invite_create
