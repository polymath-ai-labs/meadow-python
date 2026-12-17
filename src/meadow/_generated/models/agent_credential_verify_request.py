from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="AgentCredentialVerifyRequest")


@_attrs_define
class AgentCredentialVerifyRequest:
    """Optional request body for `POST /v1/agent-credentials/{id}/verify`. Unknown fields return 400.

    Attributes:
        model (str | Unset): Optional model for Claude Code token counting. Other agents ignore this field.
    """

    model: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        model = self.model

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if model is not UNSET:
            field_dict["model"] = model

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        model = d.pop("model", UNSET)

        agent_credential_verify_request = cls(
            model=model,
        )

        return agent_credential_verify_request
