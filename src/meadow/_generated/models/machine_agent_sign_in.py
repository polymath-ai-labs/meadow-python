from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.agent import Agent

T = TypeVar("T", bound="MachineAgentSignIn")


@_attrs_define
class MachineAgentSignIn:
    """One coding agent sign-in attached to a machine, without its secret.

    Attributes:
        agent (Agent): A coding agent whose sign-in you can store in your account. `codex` is the OpenAI Codex CLI.
            `claude-code` is Anthropic's Claude Code CLI. `antigravity` is Google's Antigravity CLI (`agy`).
        sign_in (str): The name of the stored sign-in written to the machine. Never the credential itself.
    """

    agent: Agent
    sign_in: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        agent = self.agent.value

        sign_in = self.sign_in

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "agent": agent,
                "sign_in": sign_in,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        agent = Agent(d.pop("agent"))

        sign_in = d.pop("sign_in")

        machine_agent_sign_in = cls(
            agent=agent,
            sign_in=sign_in,
        )

        machine_agent_sign_in.additional_properties = d
        return machine_agent_sign_in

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
