from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.provider_slug import ProviderSlug
from ..types import UNSET, Unset

T = TypeVar("T", bound="ModelRouting")


@_attrs_define
class ModelRouting:
    """Which model providers may serve a request, and in what order. Send it as
    `provider` on a model request, or store it on a project as `routing.models`. The
    field names follow OpenRouter's `provider` object. A field set on the request
    replaces the same field from the project. Fields the request leaves out keep
    the project's value. Every entry must be a model provider. An unknown field
    returns 400.

        Attributes:
            order (list[ProviderSlug] | Unset): Providers to try first, in this order. Providers not named are still tried
                afterwards, in the default order. When neither the request nor the project
                sets it, Meadow uses the model's own vendor, then hosts (`azure`,
                `bedrock`, `vertex`, `fireworks`), then `openrouter`. Providers the account
                has no key for are skipped.
            only (list[ProviderSlug] | Unset): Use only these providers. Others are never tried.
            ignore (list[ProviderSlug] | Unset): Never use these providers.
            allow_fallbacks (bool | Unset): When false, only the first provider is tried, and the ids in `models` are not
                tried. Default: True.
    """

    order: list[ProviderSlug] | Unset = UNSET
    only: list[ProviderSlug] | Unset = UNSET
    ignore: list[ProviderSlug] | Unset = UNSET
    allow_fallbacks: bool | Unset = True
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        order: list[str] | Unset = UNSET
        if not isinstance(self.order, Unset):
            order = []
            for order_item_data in self.order:
                order_item = order_item_data.value
                order.append(order_item)

        only: list[str] | Unset = UNSET
        if not isinstance(self.only, Unset):
            only = []
            for only_item_data in self.only:
                only_item = only_item_data.value
                only.append(only_item)

        ignore: list[str] | Unset = UNSET
        if not isinstance(self.ignore, Unset):
            ignore = []
            for ignore_item_data in self.ignore:
                ignore_item = ignore_item_data.value
                ignore.append(ignore_item)

        allow_fallbacks = self.allow_fallbacks

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if order is not UNSET:
            field_dict["order"] = order
        if only is not UNSET:
            field_dict["only"] = only
        if ignore is not UNSET:
            field_dict["ignore"] = ignore
        if allow_fallbacks is not UNSET:
            field_dict["allow_fallbacks"] = allow_fallbacks

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _order = d.pop("order", UNSET)
        order: list[ProviderSlug] | Unset = UNSET
        if _order is not UNSET:
            order = []
            for order_item_data in _order:
                order_item = ProviderSlug(order_item_data)

                order.append(order_item)

        _only = d.pop("only", UNSET)
        only: list[ProviderSlug] | Unset = UNSET
        if _only is not UNSET:
            only = []
            for only_item_data in _only:
                only_item = ProviderSlug(only_item_data)

                only.append(only_item)

        _ignore = d.pop("ignore", UNSET)
        ignore: list[ProviderSlug] | Unset = UNSET
        if _ignore is not UNSET:
            ignore = []
            for ignore_item_data in _ignore:
                ignore_item = ProviderSlug(ignore_item_data)

                ignore.append(ignore_item)

        allow_fallbacks = d.pop("allow_fallbacks", UNSET)

        model_routing = cls(
            order=order,
            only=only,
            ignore=ignore,
            allow_fallbacks=allow_fallbacks,
        )

        model_routing.additional_properties = d
        return model_routing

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
