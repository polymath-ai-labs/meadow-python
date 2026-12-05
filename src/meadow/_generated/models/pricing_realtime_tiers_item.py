from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="PricingRealtimeTiersItem")


@_attrs_define
class PricingRealtimeTiersItem:
    """
    Attributes:
        min_prompt_tokens (int):  Example: 200000.
        text_input (str):  Example: 2.5.
        cached_input (str):  Example: 0.4.
        text_output (str):  Example: 5.
    """

    min_prompt_tokens: int
    text_input: str
    cached_input: str
    text_output: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        min_prompt_tokens = self.min_prompt_tokens

        text_input = self.text_input

        cached_input = self.cached_input

        text_output = self.text_output

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "min_prompt_tokens": min_prompt_tokens,
                "text_input": text_input,
                "cached_input": cached_input,
                "text_output": text_output,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        min_prompt_tokens = d.pop("min_prompt_tokens")

        text_input = d.pop("text_input")

        cached_input = d.pop("cached_input")

        text_output = d.pop("text_output")

        pricing_realtime_tiers_item = cls(
            min_prompt_tokens=min_prompt_tokens,
            text_input=text_input,
            cached_input=cached_input,
            text_output=text_output,
        )

        pricing_realtime_tiers_item.additional_properties = d
        return pricing_realtime_tiers_item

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
