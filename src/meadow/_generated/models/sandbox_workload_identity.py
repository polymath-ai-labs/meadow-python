from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.sandbox_workload_identity_mode import SandboxWorkloadIdentityMode

T = TypeVar("T", bound="SandboxWorkloadIdentity")


@_attrs_define
class SandboxWorkloadIdentity:
    """The workload identity the create granted. Left out when none. It never holds a
    token or a claim.

        Attributes:
            grant_id (str): The id of the grant, as in the `sandbox.workload_identity.granted` audit entries.
            mode (SandboxWorkloadIdentityMode): Which kind of token the sandbox gets.
            audiences (list[str]): The audiences of its tokens.
    """

    grant_id: str
    mode: SandboxWorkloadIdentityMode
    audiences: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        grant_id = self.grant_id

        mode = self.mode.value

        audiences = self.audiences

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "grant_id": grant_id,
                "mode": mode,
                "audiences": audiences,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        grant_id = d.pop("grant_id")

        mode = SandboxWorkloadIdentityMode(d.pop("mode"))

        audiences = cast(list[str], d.pop("audiences"))

        sandbox_workload_identity = cls(
            grant_id=grant_id,
            mode=mode,
            audiences=audiences,
        )

        sandbox_workload_identity.additional_properties = d
        return sandbox_workload_identity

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
