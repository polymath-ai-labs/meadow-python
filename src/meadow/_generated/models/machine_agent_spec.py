from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.agent import Agent
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.agent_sign_in_pool_selector import AgentSignInPoolSelector


T = TypeVar("T", bound="MachineAgentSpec")


@_attrs_define
class MachineAgentSpec:
    """One coding agent sign-in to inject into a machine at create time.

    Attributes:
        agent (Agent): A coding agent whose sign-in a project can store. `codex` is the OpenAI Codex CLI. `claude-code`
            is Anthropic's Claude Code CLI. `antigravity` is Google's Antigravity CLI (`agy`).
        sign_in (str | Unset): Name of the stored sign-in to use for `agent`. Left out, Meadow picks the caller's least-
            recently-used sign-in for that agent that is not cooling down (or `default` for `codex`).
        pool (AgentSignInPoolSelector | Unset): A pool of the caller's own `claude-code` sign-ins for a
            `private_owner_only`
            machine. Send exactly one of `names` and `all_owned`. `all_owned` takes every
            sign-in you store in the project now; one stored later needs a new attachment.
            An empty list never means all. Every name must be one you stored: another
            person's name refuses the whole pool with 403 `agent_sign_in_not_yours`. Behind
            the `agent-sign-in-pools` feature flag.
    """

    agent: Agent
    sign_in: str | Unset = UNSET
    pool: AgentSignInPoolSelector | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        agent = self.agent.value

        sign_in = self.sign_in

        pool: dict[str, Any] | Unset = UNSET
        if not isinstance(self.pool, Unset):
            pool = self.pool.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "agent": agent,
            }
        )
        if sign_in is not UNSET:
            field_dict["sign_in"] = sign_in
        if pool is not UNSET:
            field_dict["pool"] = pool

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_sign_in_pool_selector import AgentSignInPoolSelector  # noqa: PLC0415

        d = dict(src_dict)
        agent = Agent(d.pop("agent"))

        sign_in = d.pop("sign_in", UNSET)

        _pool = d.pop("pool", UNSET)
        pool: AgentSignInPoolSelector | Unset
        if isinstance(_pool, Unset):
            pool = UNSET
        else:
            pool = AgentSignInPoolSelector.from_dict(_pool)

        machine_agent_spec = cls(
            agent=agent,
            sign_in=sign_in,
            pool=pool,
        )

        return machine_agent_spec
