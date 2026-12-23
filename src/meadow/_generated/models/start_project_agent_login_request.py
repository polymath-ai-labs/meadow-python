from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="StartProjectAgentLoginRequest")


@_attrs_define
class StartProjectAgentLoginRequest:
    """
    Attributes:
        agent (str): Either `codex` or `claude-code`.
        name (str): Sign-in name (1 to 64 of a-z, 0-9, `_` and `-`).
        replace (bool | Unset): Replace your existing sign-in only after approval.
    """

    agent: str
    name: str
    replace: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        agent = self.agent

        name = self.name

        replace = self.replace

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "agent": agent,
                "name": name,
            }
        )
        if replace is not UNSET:
            field_dict["replace"] = replace

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        agent = d.pop("agent")

        name = d.pop("name")

        replace = d.pop("replace", UNSET)

        start_project_agent_login_request = cls(
            agent=agent,
            name=name,
            replace=replace,
        )

        return start_project_agent_login_request
