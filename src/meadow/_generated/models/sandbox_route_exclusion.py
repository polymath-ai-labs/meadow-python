from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.sandbox_route_exclusion_provider import SandboxRouteExclusionProvider
from ..types import UNSET, Unset

T = TypeVar("T", bound="SandboxRouteExclusion")


@_attrs_define
class SandboxRouteExclusion:
    """
    Attributes:
        provider (SandboxRouteExclusionProvider):
        reason (str): `no_provider_key` or `unsupported`, as in `attempts[].reason`.
        detail (None | str | Unset): What the vendor cannot meet, for `unsupported`.
    """

    provider: SandboxRouteExclusionProvider
    reason: str
    detail: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        provider = self.provider.value

        reason = self.reason

        detail: None | str | Unset
        if isinstance(self.detail, Unset):
            detail = UNSET
        else:
            detail = self.detail

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "provider": provider,
                "reason": reason,
            }
        )
        if detail is not UNSET:
            field_dict["detail"] = detail

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        provider = SandboxRouteExclusionProvider(d.pop("provider"))

        reason = d.pop("reason")

        def _parse_detail(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        detail = _parse_detail(d.pop("detail", UNSET))

        sandbox_route_exclusion = cls(
            provider=provider,
            reason=reason,
            detail=detail,
        )

        sandbox_route_exclusion.additional_properties = d
        return sandbox_route_exclusion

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
