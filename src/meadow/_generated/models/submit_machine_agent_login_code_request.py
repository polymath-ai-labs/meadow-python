from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="SubmitMachineAgentLoginCodeRequest")


@_attrs_define
class SubmitMachineAgentLoginCodeRequest:
    """Request body for `POST /v1/machines/{machine_id}/agent-logins/{login_id}/code`.

    Attributes:
        code (str): Single-line authorization code returned by the official provider login page. Must not contain
            newlines or control characters. Never stored or logged by Meadow.
    """

    code: str = _attrs_field(repr=False)

    def to_dict(self) -> dict[str, Any]:
        code = self.code

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "code": code,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        code = d.pop("code")

        submit_machine_agent_login_code_request = cls(
            code=code,
        )

        return submit_machine_agent_login_code_request
