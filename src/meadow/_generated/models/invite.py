from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.invite_email_status import InviteEmailStatus
from ..models.role import Role

T = TypeVar("T", bound="Invite")


@_attrs_define
class Invite:
    """
    Attributes:
        id (str): The invite id (`inv_...`), 130 random bits.
        email (str): The invited address, lowercased.
        role (Role): A person's role in the account. `owner`: everything, and people. `admin`:
            everything except people. `member`: changing keys without the `admin` scope that
            they minted, stopping sandboxes, deleting images, and every read, every key
            included. `viewer` (shown as
            Read-only): every read. The dashboard labels `viewer` "Read-only".
        invited_by (None | str): The user id of the owner who sent it. Null when the Meadow team created it.
        created_at (datetime.datetime):
        expires_at (datetime.datetime): 7 days after `created_at`.
        email_status (InviteEmailStatus): The invite email. `sent`: the mail provider took the latest one. `pending`: it
            is being sent, or tried again soon after a failure. `failed`: it was not sent,
            and `email_error` says why. `not_sent`: Meadow sent no email, because this
            server sends none (`email_error` `not_configured`) or the Meadow team made the
            invite (`email_error` null). Invites made before 2026-12-01 are `not_sent`.
        email_sent_at (datetime.datetime | None): When the mail provider last took an email for this invite. Null when
            never.
        email_error (None | str): Why the email was not sent: `not_configured` (this server sends no email),
            `account_limit` (the account sent 100 invite emails in 24 hours) or
            `send_failed` (the mail provider refused it, it failed 5 times, the address
            had all the invite emails it may get today, or it is on a test domain such as
            `example.com`). Null otherwise. More values may
            come: treat an unknown one as `send_failed`.
    """

    id: str
    email: str
    role: Role
    invited_by: None | str
    created_at: datetime.datetime
    expires_at: datetime.datetime
    email_status: InviteEmailStatus
    email_sent_at: datetime.datetime | None
    email_error: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        email = self.email

        role = self.role.value

        invited_by: None | str
        invited_by = self.invited_by

        created_at = self.created_at.isoformat()

        expires_at = self.expires_at.isoformat()

        email_status = self.email_status.value

        email_sent_at: None | str
        if isinstance(self.email_sent_at, datetime.datetime):
            email_sent_at = self.email_sent_at.isoformat()
        else:
            email_sent_at = self.email_sent_at

        email_error: None | str
        email_error = self.email_error

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "email": email,
                "role": role,
                "invited_by": invited_by,
                "created_at": created_at,
                "expires_at": expires_at,
                "email_status": email_status,
                "email_sent_at": email_sent_at,
                "email_error": email_error,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        email = d.pop("email")

        role = Role(d.pop("role"))

        def _parse_invited_by(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        invited_by = _parse_invited_by(d.pop("invited_by"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        email_status = InviteEmailStatus(d.pop("email_status"))

        def _parse_email_sent_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                email_sent_at_type_0 = datetime.datetime.fromisoformat(data)

                return email_sent_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        email_sent_at = _parse_email_sent_at(d.pop("email_sent_at"))

        def _parse_email_error(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        email_error = _parse_email_error(d.pop("email_error"))

        invite = cls(
            id=id,
            email=email,
            role=role,
            invited_by=invited_by,
            created_at=created_at,
            expires_at=expires_at,
            email_status=email_status,
            email_sent_at=email_sent_at,
            email_error=email_error,
        )

        invite.additional_properties = d
        return invite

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
