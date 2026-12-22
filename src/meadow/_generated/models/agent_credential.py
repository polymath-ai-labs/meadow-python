from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.agent import Agent
from ..types import UNSET, Unset

T = TypeVar("T", bound="AgentCredential")


@_attrs_define
class AgentCredential:
    """One of your stored user-level coding agent sign-ins, without the sign-in itself.

    Attributes:
        agent (Agent): A coding agent whose sign-in you can store in your account. `codex` is the OpenAI Codex CLI.
            `claude-code` is Anthropic's Claude Code CLI. `antigravity` is Google's Antigravity CLI (`agy`).
        name (str): The sign-in's name (1 to 64 of a-z, 0-9, `_` and `-`).
        last4 (str): The last four characters of the Codex or Antigravity refresh token or of the Claude Code token, so
            you can tell which login is stored.
        last_used_at (datetime.datetime | None): When a machine create last picked this sign-in, or null when no create
            has picked it.
        created_by_user_id (None | str): The person this sign-in belongs to: the signed-in person who stored it,
            or the person who created the key that stored it. Only that person, or a
            human-created key they created, can view, use, rename, verify, or delete it.
        created_at (datetime.datetime): When this sign-in was first stored.
        updated_at (datetime.datetime): When this sign-in was last stored, replaced, or renamed.
        id (str | Unset): The stored sign-in's fixed id (`ac_...`).
        project_id (None | str | Unset): Null for user-level sign-ins (which work across every project the owner belongs
            to).
        account_email (str | Unset): The connected provider account email when reported during sign-in. Omitted when
            unavailable.
    """

    agent: Agent
    name: str
    last4: str
    last_used_at: datetime.datetime | None
    created_by_user_id: None | str
    created_at: datetime.datetime
    updated_at: datetime.datetime
    id: str | Unset = UNSET
    project_id: None | str | Unset = UNSET
    account_email: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        agent = self.agent.value

        name = self.name

        last4 = self.last4

        last_used_at: None | str
        if isinstance(self.last_used_at, datetime.datetime):
            last_used_at = self.last_used_at.isoformat()
        else:
            last_used_at = self.last_used_at

        created_by_user_id: None | str
        created_by_user_id = self.created_by_user_id

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        id = self.id

        project_id: None | str | Unset
        if isinstance(self.project_id, Unset):
            project_id = UNSET
        else:
            project_id = self.project_id

        account_email = self.account_email

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "agent": agent,
                "name": name,
                "last4": last4,
                "last_used_at": last_used_at,
                "created_by_user_id": created_by_user_id,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if id is not UNSET:
            field_dict["id"] = id
        if project_id is not UNSET:
            field_dict["project_id"] = project_id
        if account_email is not UNSET:
            field_dict["account_email"] = account_email

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        agent = Agent(d.pop("agent"))

        name = d.pop("name")

        last4 = d.pop("last4")

        def _parse_last_used_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_used_at_type_0 = datetime.datetime.fromisoformat(data)

                return last_used_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        last_used_at = _parse_last_used_at(d.pop("last_used_at"))

        def _parse_created_by_user_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        created_by_user_id = _parse_created_by_user_id(d.pop("created_by_user_id"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        id = d.pop("id", UNSET)

        def _parse_project_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        project_id = _parse_project_id(d.pop("project_id", UNSET))

        account_email = d.pop("account_email", UNSET)

        agent_credential = cls(
            agent=agent,
            name=name,
            last4=last4,
            last_used_at=last_used_at,
            created_by_user_id=created_by_user_id,
            created_at=created_at,
            updated_at=updated_at,
            id=id,
            project_id=project_id,
            account_email=account_email,
        )

        agent_credential.additional_properties = d
        return agent_credential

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
