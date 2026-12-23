from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.agent_profile_create_harnesses import AgentProfileCreateHarnesses


T = TypeVar("T", bound="AgentProfileCreate")


@_attrs_define
class AgentProfileCreate:
    """Create a personal agent harness profile. Unknown fields return 400.

    Attributes:
        name (str): Profile name (1 to 64 of a-z, 0-9, `_` and `-`).
        harnesses (AgentProfileCreateHarnesses): Map of harness slug (`claude-code`, `codex`, `antigravity`, `opencode`)
            to its configuration.
        is_default (bool | Unset): When true, marks this profile as your starred default and clears any previous default
            atomically.
    """

    name: str
    harnesses: AgentProfileCreateHarnesses
    is_default: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        harnesses = self.harnesses.to_dict()

        is_default = self.is_default

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "harnesses": harnesses,
            }
        )
        if is_default is not UNSET:
            field_dict["is_default"] = is_default

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_profile_create_harnesses import AgentProfileCreateHarnesses  # noqa: PLC0415

        d = dict(src_dict)
        name = d.pop("name")

        harnesses = AgentProfileCreateHarnesses.from_dict(d.pop("harnesses"))

        is_default = d.pop("is_default", UNSET)

        agent_profile_create = cls(
            name=name,
            harnesses=harnesses,
            is_default=is_default,
        )

        return agent_profile_create
