from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="MachineCreateEnv")


@_attrs_define
class MachineCreateEnv:
    """Environment variables for every command in the machine. Keys must not be empty. Values are never returned by the
    API.
    Unless `model_access` or a `profile` with a `project_relay` harness is sent, Meadow does not set `MEADOW_BASE_URL`
    or `MEADOW_API_KEY` in a machine. Setting any variable injected by `model_access` or `profile` in `env` returns 400.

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
        machine_create_env = cls()

        machine_create_env.additional_properties = d
        return machine_create_env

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
