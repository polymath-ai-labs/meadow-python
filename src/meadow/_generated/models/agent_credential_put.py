from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AgentCredentialPut")


@_attrs_define
class AgentCredentialPut:
    """Unknown fields return 400.

    Attributes:
        credential (str): The sign-in, as text. For `codex`, the whole content of the `auth.json` file
            that `codex login` wrote after Sign in with ChatGPT. For `claude-code`, the
            token `claude setup-token` printed (`sk-ant-oat...`). For `antigravity`, the
            whole content of the `antigravity-oauth-token` file `agy` wrote under
            `AGY_CLI_FORCE_FILE_TOKEN_STORAGE=1`. Never returned.
    """

    credential: str = _attrs_field(repr=False)

    def to_dict(self) -> dict[str, Any]:
        credential = self.credential

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "credential": credential,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        credential = d.pop("credential")

        agent_credential_put = cls(
            credential=credential,
        )

        return agent_credential_put
