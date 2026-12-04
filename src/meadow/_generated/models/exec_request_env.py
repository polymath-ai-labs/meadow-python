from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ExecRequestEnv")


@_attrs_define
class ExecRequestEnv:
    """Extra environment variables for this command, added to the sandbox's own. Names are shell variable names and must
    not start with `MEADOW_EXEC_ENV_`. Meadow passes the values in the provider's own exec call, never in a command line
    or a file in the sandbox.

    """

    additional_properties: dict[str, str] = _attrs_field(init=False, factory=dict, repr=False)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        exec_request_env = cls()

        exec_request_env.additional_properties = d
        return exec_request_env

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> str:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: str) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
