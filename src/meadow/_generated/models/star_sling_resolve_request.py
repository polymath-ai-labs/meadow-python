from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.star_sling_resolve_request_target import StarSlingResolveRequestTarget
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.star_sling_resolve_input import StarSlingResolveInput


T = TypeVar("T", bound="StarSlingResolveRequest")


@_attrs_define
class StarSlingResolveRequest:
    """
    Attributes:
        input_ (StarSlingResolveInput):
        target (StarSlingResolveRequestTarget | Unset): Optional resolution target bias.
    """

    input_: StarSlingResolveInput
    target: StarSlingResolveRequestTarget | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        input_ = self.input_.to_dict()

        target: str | Unset = UNSET
        if not isinstance(self.target, Unset):
            target = self.target.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "input": input_,
            }
        )
        if target is not UNSET:
            field_dict["target"] = target

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.star_sling_resolve_input import StarSlingResolveInput  # noqa: PLC0415

        d = dict(src_dict)
        input_ = StarSlingResolveInput.from_dict(d.pop("input"))

        _target = d.pop("target", UNSET)
        target: StarSlingResolveRequestTarget | Unset
        if isinstance(_target, Unset):
            target = UNSET
        else:
            target = StarSlingResolveRequestTarget(_target)

        star_sling_resolve_request = cls(
            input_=input_,
            target=target,
        )

        star_sling_resolve_request.additional_properties = d
        return star_sling_resolve_request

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
