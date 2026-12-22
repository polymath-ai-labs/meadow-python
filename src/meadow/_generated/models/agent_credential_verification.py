from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.agent import Agent
from ..models.agent_credential_verification_status import AgentCredentialVerificationStatus

T = TypeVar("T", bound="AgentCredentialVerification")


@_attrs_define
class AgentCredentialVerification:
    """Structured health check result for one stored coding agent sign-in. Never contains secrets or raw upstream error
    bodies.

        Attributes:
            id (str): The stored sign-in id (`ac_...`).
            agent (Agent): A coding agent whose sign-in you can store in your account. `codex` is the OpenAI Codex CLI.
                `claude-code` is Anthropic's Claude Code CLI. `antigravity` is Google's Antigravity CLI (`agy`).
            name (str): The sign-in's name.
            status (AgentCredentialVerificationStatus): Structured health status returned by `POST /v1/agent-
                credentials/{id}/verify`.
            rate_limited_until (datetime.datetime | None): When a rate limit or cooldown is expected to reset, in UTC, or
                null when not applicable or unknown.
            checked_at (datetime.datetime): When Meadow completed the health check, in UTC.
            detail (str): Safe, scrubbed human-readable summary of the verification outcome.
    """

    id: str
    agent: Agent
    name: str
    status: AgentCredentialVerificationStatus
    rate_limited_until: datetime.datetime | None
    checked_at: datetime.datetime
    detail: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        agent = self.agent.value

        name = self.name

        status = self.status.value

        rate_limited_until: None | str
        if isinstance(self.rate_limited_until, datetime.datetime):
            rate_limited_until = self.rate_limited_until.isoformat()
        else:
            rate_limited_until = self.rate_limited_until

        checked_at = self.checked_at.isoformat()

        detail = self.detail

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "agent": agent,
                "name": name,
                "status": status,
                "rate_limited_until": rate_limited_until,
                "checked_at": checked_at,
                "detail": detail,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        agent = Agent(d.pop("agent"))

        name = d.pop("name")

        status = AgentCredentialVerificationStatus(d.pop("status"))

        def _parse_rate_limited_until(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                rate_limited_until_type_0 = datetime.datetime.fromisoformat(data)

                return rate_limited_until_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        rate_limited_until = _parse_rate_limited_until(d.pop("rate_limited_until"))

        checked_at = datetime.datetime.fromisoformat(d.pop("checked_at"))

        detail = d.pop("detail")

        agent_credential_verification = cls(
            id=id,
            agent=agent,
            name=name,
            status=status,
            rate_limited_until=rate_limited_until,
            checked_at=checked_at,
            detail=detail,
        )

        agent_credential_verification.additional_properties = d
        return agent_credential_verification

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
