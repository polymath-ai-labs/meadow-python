from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.agent import Agent
from ..models.machine_agent_login_mode import MachineAgentLoginMode
from ..types import UNSET, Unset

T = TypeVar("T", bound="StartMachineAgentLoginRequest")


@_attrs_define
class StartMachineAgentLoginRequest:
    """Request body for `POST /v1/machines/{machine_id}/agent-logins`.

    Attributes:
        agent (Agent): A coding agent whose sign-in you can store in your account. `codex` is the OpenAI Codex CLI.
            `claude-code` is Anthropic's Claude Code CLI. `antigravity` is Google's Antigravity CLI (`agy`).
        alias (str): Explicit private alias for this account (lowercase letters, digits, `_`, or `-`, 1 to 64
            characters). Never falls back silently to `default`.
        mode (MachineAgentLoginMode | Unset): Official client authentication flow used inside the private machine.
        expected_generation (int | Unset): Optional optimistic concurrency check against the current generation for
            `(owner_user_id, machine_id, agent)`. Returns 409 conflict on mismatch.
    """

    agent: Agent
    alias: str
    mode: MachineAgentLoginMode | Unset = UNSET
    expected_generation: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        agent = self.agent.value

        alias = self.alias

        mode: str | Unset = UNSET
        if not isinstance(self.mode, Unset):
            mode = self.mode.value

        expected_generation = self.expected_generation

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "agent": agent,
                "alias": alias,
            }
        )
        if mode is not UNSET:
            field_dict["mode"] = mode
        if expected_generation is not UNSET:
            field_dict["expected_generation"] = expected_generation

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        agent = Agent(d.pop("agent"))

        alias = d.pop("alias")

        _mode = d.pop("mode", UNSET)
        mode: MachineAgentLoginMode | Unset
        if isinstance(_mode, Unset):
            mode = UNSET
        else:
            mode = MachineAgentLoginMode(_mode)

        expected_generation = d.pop("expected_generation", UNSET)

        start_machine_agent_login_request = cls(
            agent=agent,
            alias=alias,
            mode=mode,
            expected_generation=expected_generation,
        )

        return start_machine_agent_login_request
