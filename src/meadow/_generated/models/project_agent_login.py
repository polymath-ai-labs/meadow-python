from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ProjectAgentLogin")


@_attrs_define
class ProjectAgentLogin:
    """
    Attributes:
        id (str): Coding agent sign-in attempt ID.
        agent (str): Coding agent.
        name (str): Coding agent sign-in name.
        status (str): One of pending, saving, connected, cancelled, expired or failed.
        expires_at (datetime.datetime): Expiry time in UTC.
        interval_seconds (int): Minimum delay between status requests.
        verification_url (str | Unset): Provider approval URL shown only when starting.
        user_code (str | Unset): Short Codex device code shown only when starting.
    """

    id: str
    agent: str
    name: str
    status: str
    expires_at: datetime.datetime
    interval_seconds: int
    verification_url: str | Unset = _attrs_field(default=UNSET, repr=False)
    user_code: str | Unset = _attrs_field(default=UNSET, repr=False)
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        agent = self.agent

        name = self.name

        status = self.status

        expires_at = self.expires_at.isoformat()

        interval_seconds = self.interval_seconds

        verification_url = self.verification_url

        user_code = self.user_code

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "agent": agent,
                "name": name,
                "status": status,
                "expires_at": expires_at,
                "interval_seconds": interval_seconds,
            }
        )
        if verification_url is not UNSET:
            field_dict["verification_url"] = verification_url
        if user_code is not UNSET:
            field_dict["user_code"] = user_code

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        agent = d.pop("agent")

        name = d.pop("name")

        status = d.pop("status")

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        interval_seconds = d.pop("interval_seconds")

        verification_url = d.pop("verification_url", UNSET)

        user_code = d.pop("user_code", UNSET)

        project_agent_login = cls(
            id=id,
            agent=agent,
            name=name,
            status=status,
            expires_at=expires_at,
            interval_seconds=interval_seconds,
            verification_url=verification_url,
            user_code=user_code,
        )

        project_agent_login.additional_properties = d
        return project_agent_login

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
