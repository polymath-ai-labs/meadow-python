from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="AgentSignInPoolSelector")


@_attrs_define
class AgentSignInPoolSelector:
    """A pool of the caller's own `claude-code` sign-ins for a `private_owner_only`
    machine. Send exactly one of `names` and `all_owned`. `all_owned` takes every
    `claude-code` sign-in you store in your account now (up to 20); one stored
    later needs a new attachment. An empty list never means all. Because
    sign-ins are strictly personal, any unknown name or name belonging to another
    person returns 400 `parameter_invalid`, and `all_owned` with more than 20
    migrated sign-ins returns 400 `parameter_invalid`. Behind the
    `agent-sign-in-pools` feature flag.

        Attributes:
            names (list[str] | Unset):
            all_owned (bool | Unset):
    """

    names: list[str] | Unset = UNSET
    all_owned: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        names: list[str] | Unset = UNSET
        if not isinstance(self.names, Unset):
            names = self.names

        all_owned = self.all_owned

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if names is not UNSET:
            field_dict["names"] = names
        if all_owned is not UNSET:
            field_dict["all_owned"] = all_owned

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        names = cast(list[str], d.pop("names", UNSET))

        all_owned = d.pop("all_owned", UNSET)

        agent_sign_in_pool_selector = cls(
            names=names,
            all_owned=all_owned,
        )

        return agent_sign_in_pool_selector
