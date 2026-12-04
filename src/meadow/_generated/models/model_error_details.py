from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.model_error_details_excluded_item import ModelErrorDetailsExcludedItem


T = TypeVar("T", bound="ModelErrorDetails")


@_attrs_define
class ModelErrorDetails:
    """The data of a code a caller acts on. `no_provider_meets_zdr` sets `excluded`.
    `parameter_unsupported_for_model` sets `model`, `provider`, `format`, and
    `allowed` and `use_instead` when they apply.

        Attributes:
            excluded (list[ModelErrorDetailsExcludedItem] | Unset): Each provider left out of a zero data retention call,
                and why.
            model (str | Unset): The catalog model that cannot honour the field.
            provider (str | Unset): The provider the refused attempt would have called.
            format_ (str | Unset): The format the call would have been sent in.
            allowed (Any | Unset): The values the model takes (an array), or the range (an object with `min` and `max`).
            use_instead (str | Unset): The field or route to use instead.
    """

    excluded: list[ModelErrorDetailsExcludedItem] | Unset = UNSET
    model: str | Unset = UNSET
    provider: str | Unset = UNSET
    format_: str | Unset = UNSET
    allowed: Any | Unset = UNSET
    use_instead: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        excluded: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.excluded, Unset):
            excluded = []
            for excluded_item_data in self.excluded:
                excluded_item = excluded_item_data.to_dict()
                excluded.append(excluded_item)

        model = self.model

        provider = self.provider

        format_ = self.format_

        allowed = self.allowed

        use_instead = self.use_instead

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if excluded is not UNSET:
            field_dict["excluded"] = excluded
        if model is not UNSET:
            field_dict["model"] = model
        if provider is not UNSET:
            field_dict["provider"] = provider
        if format_ is not UNSET:
            field_dict["format"] = format_
        if allowed is not UNSET:
            field_dict["allowed"] = allowed
        if use_instead is not UNSET:
            field_dict["use_instead"] = use_instead

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.model_error_details_excluded_item import ModelErrorDetailsExcludedItem  # noqa: PLC0415

        d = dict(src_dict)
        _excluded = d.pop("excluded", UNSET)
        excluded: list[ModelErrorDetailsExcludedItem] | Unset = UNSET
        if _excluded is not UNSET:
            excluded = []
            for excluded_item_data in _excluded:
                excluded_item = ModelErrorDetailsExcludedItem.from_dict(excluded_item_data)

                excluded.append(excluded_item)

        model = d.pop("model", UNSET)

        provider = d.pop("provider", UNSET)

        format_ = d.pop("format", UNSET)

        allowed = d.pop("allowed", UNSET)

        use_instead = d.pop("use_instead", UNSET)

        model_error_details = cls(
            excluded=excluded,
            model=model,
            provider=provider,
            format_=format_,
            allowed=allowed,
            use_instead=use_instead,
        )

        model_error_details.additional_properties = d
        return model_error_details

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
