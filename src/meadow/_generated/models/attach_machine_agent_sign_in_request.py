from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.agent import Agent
from ..types import UNSET, Unset

T = TypeVar("T", bound="AttachMachineAgentSignInRequest")


@_attrs_define
class AttachMachineAgentSignInRequest:
    """Request body for `POST /v1/machines/{machine_id}/agent-sign-ins`.

    Attributes:
        agent (Agent): A coding agent whose sign-in a project can store. `codex` is the OpenAI Codex CLI. `claude-code`
            is Anthropic's Claude Code CLI. `antigravity` is Google's Antigravity CLI (`agy`).
        sign_in (str | Unset): Name of the stored sign-in to attach. Left out, Meadow picks the caller's least-recently-
            used sign-in for that agent (or `default` for `codex`).
        replace (bool | Unset): When true, replace an already-attached sign-in for `agent` on this machine instead of
            returning 409 conflict. Default: False.
    """

    agent: Agent
    sign_in: str | Unset = UNSET
    replace: bool | Unset = False

    def to_dict(self) -> dict[str, Any]:
        agent = self.agent.value

        sign_in = self.sign_in

        replace = self.replace

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "agent": agent,
            }
        )
        if sign_in is not UNSET:
            field_dict["sign_in"] = sign_in
        if replace is not UNSET:
            field_dict["replace"] = replace

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        agent = Agent(d.pop("agent"))

        sign_in = d.pop("sign_in", UNSET)

        replace = d.pop("replace", UNSET)

        attach_machine_agent_sign_in_request = cls(
            agent=agent,
            sign_in=sign_in,
            replace=replace,
        )

        return attach_machine_agent_sign_in_request
