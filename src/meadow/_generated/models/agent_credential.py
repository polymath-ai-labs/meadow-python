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
    """A project's stored sign-in for one agent, without the sign-in itself.

    Attributes:
        agent (Agent): A coding agent whose sign-in a project can store. `codex` is the OpenAI Codex CLI. `claude-code`
            is Anthropic's Claude Code CLI. `antigravity` is Google's Antigravity CLI (`agy`).
        name (str): The sign-in's name. A `codex` sign-in is always `default`.
        project_id (str): The project the sign-in belongs to.
        last4 (str): The last four characters of the Codex or Antigravity refresh token or of the Claude Code token, so
            you can tell which login is stored.
        last_used_at (datetime.datetime | None): When a machine create last picked this sign-in. Null for `codex`, and
            for a sign-in no create has picked.
        created_by_user_id (None | str): The person a `claude-code` or `antigravity` sign-in belongs to: the signed-in
            person who stored it, or the person who created the key that stored it. Only
            that person, or a key they created, can start a machine with it. Null for
            `codex`, which any key of the project with the `machines` scope can use.
        created_at (datetime.datetime): When a sign-in with this agent and name was first stored in the project.
        updated_at (datetime.datetime): When the sign-in was last stored or replaced.
        id (str | Unset): The stored sign-in's fixed id (`ac_...`).
        account_email (str | Unset): The connected provider account email when reported during sign-in. Omitted when
            unavailable.
    """

    agent: Agent
    name: str
    project_id: str
    last4: str
    last_used_at: datetime.datetime | None
    created_by_user_id: None | str
    created_at: datetime.datetime
    updated_at: datetime.datetime
    id: str | Unset = UNSET
    account_email: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        agent = self.agent.value

        name = self.name

        project_id = self.project_id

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

        account_email = self.account_email

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "agent": agent,
                "name": name,
                "project_id": project_id,
                "last4": last4,
                "last_used_at": last_used_at,
                "created_by_user_id": created_by_user_id,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if id is not UNSET:
            field_dict["id"] = id
        if account_email is not UNSET:
            field_dict["account_email"] = account_email

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        agent = Agent(d.pop("agent"))

        name = d.pop("name")

        project_id = d.pop("project_id")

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

        account_email = d.pop("account_email", UNSET)

        agent_credential = cls(
            agent=agent,
            name=name,
            project_id=project_id,
            last4=last4,
            last_used_at=last_used_at,
            created_by_user_id=created_by_user_id,
            created_at=created_at,
            updated_at=updated_at,
            id=id,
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
