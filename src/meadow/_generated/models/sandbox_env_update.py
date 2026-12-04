from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.sandbox_env_update_set import SandboxEnvUpdateSet


T = TypeVar("T", bound="SandboxEnvUpdate")


@_attrs_define
class SandboxEnvUpdate:
    """Updates the default environment inherited by future commands in a running
    sandbox. Send `set`, `unset`, or both. Names must be valid shell variable
    names and cannot start with `MEADOW_`.

        Attributes:
            set_ (SandboxEnvUpdateSet | Unset): Environment variables to set or overwrite for future commands.
            unset (list[str] | Unset): Environment variable names to remove before applying `set`.
    """

    set_: SandboxEnvUpdateSet | Unset = UNSET
    unset: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        set_: dict[str, Any] | Unset = UNSET
        if not isinstance(self.set_, Unset):
            set_ = self.set_.to_dict()

        unset: list[str] | Unset = UNSET
        if not isinstance(self.unset, Unset):
            unset = self.unset

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if set_ is not UNSET:
            field_dict["set"] = set_
        if unset is not UNSET:
            field_dict["unset"] = unset

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.sandbox_env_update_set import SandboxEnvUpdateSet  # noqa: PLC0415

        d = dict(src_dict)
        _set_ = d.pop("set", UNSET)
        set_: SandboxEnvUpdateSet | Unset
        if isinstance(_set_, Unset):
            set_ = UNSET
        else:
            set_ = SandboxEnvUpdateSet.from_dict(_set_)

        unset = cast(list[str], d.pop("unset", UNSET))

        sandbox_env_update = cls(
            set_=set_,
            unset=unset,
        )

        sandbox_env_update.additional_properties = d
        return sandbox_env_update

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
