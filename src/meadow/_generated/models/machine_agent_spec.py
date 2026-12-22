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
        agent (Agent): A coding agent whose sign-in you can store in your account. `codex` is the OpenAI Codex CLI.
            `claude-code` is Anthropic's Claude Code CLI. `antigravity` is Google's Antigravity CLI (`agy`).
        sign_in (str | Unset): Name of your stored sign-in to use for `agent`. Left out, Meadow picks your least-
            recently-used sign-in for that agent that is not cooling down (for `antigravity`, an explicit name is required
            if you have more than one migrated sign-in).
        pool (AgentSignInPoolSelector | Unset): A pool of the caller's own `claude-code` sign-ins for a
            `private_owner_only`
            machine. Send exactly one of `names` and `all_owned`. `all_owned` takes every
            `claude-code` sign-in you store in your account now (up to 20); one stored
            later needs a new attachment. An empty list never means all. Because
            sign-ins are strictly personal, any unknown name or name belonging to another
            person returns 400 `parameter_invalid`, and `all_owned` with more than 20
            migrated sign-ins returns 400 `parameter_invalid`. Behind the
            `agent-sign-in-pools` feature flag.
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
