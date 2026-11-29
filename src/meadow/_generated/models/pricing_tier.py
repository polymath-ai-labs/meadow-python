from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PricingTier")


@_attrs_define
class PricingTier:
    """Higher prices for a prompt of at least `min_prompt_tokens` tokens.

    Attributes:
        min_prompt_tokens (int):  Example: 200000.
        input_ (str | Unset):  Example: 1.
        output (str | Unset):  Example: 5.
        cache_read (str | Unset):  Example: 0.10.
        cache_write (str | Unset): A 5 minute cache write. Example: 1.25.
        cache_write_long (str | Unset): A 1 hour cache write. Example: 2.
    """

    min_prompt_tokens: int
    input_: str | Unset = UNSET
    output: str | Unset = UNSET
    cache_read: str | Unset = UNSET
    cache_write: str | Unset = UNSET
    cache_write_long: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        min_prompt_tokens = self.min_prompt_tokens

        input_ = self.input_

        output = self.output

        cache_read = self.cache_read

        cache_write = self.cache_write

        cache_write_long = self.cache_write_long

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "min_prompt_tokens": min_prompt_tokens,
            }
        )
        if input_ is not UNSET:
            field_dict["input"] = input_
        if output is not UNSET:
            field_dict["output"] = output
        if cache_read is not UNSET:
            field_dict["cache_read"] = cache_read
        if cache_write is not UNSET:
            field_dict["cache_write"] = cache_write
        if cache_write_long is not UNSET:
            field_dict["cache_write_long"] = cache_write_long

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        min_prompt_tokens = d.pop("min_prompt_tokens")

        input_ = d.pop("input", UNSET)

        output = d.pop("output", UNSET)

        cache_read = d.pop("cache_read", UNSET)

        cache_write = d.pop("cache_write", UNSET)

        cache_write_long = d.pop("cache_write_long", UNSET)

        pricing_tier = cls(
            min_prompt_tokens=min_prompt_tokens,
            input_=input_,
            output=output,
            cache_read=cache_read,
            cache_write=cache_write,
            cache_write_long=cache_write_long,
        )

        pricing_tier.additional_properties = d
        return pricing_tier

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
