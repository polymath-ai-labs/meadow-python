from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="CustomModelPrice")


@_attrs_define
class CustomModelPrice:
    """Operator-declared token pricing for one custom model alias (or `"*"` as the
    endpoint default), in US dollars per million tokens. Both `input_per_million`
    and `output_per_million` are required (`"0"` is allowed for prepaid or partner
    endpoints).

        Attributes:
            input_per_million (str): US dollars per million input tokens, as a non-negative decimal string (`"0"` allowed,
                at most 1000000 and 12 decimal places).
            output_per_million (str): US dollars per million output tokens, as a non-negative decimal string (`"0"` allowed,
                at most 1000000 and 12 decimal places).
            cache_read_per_million (str | Unset): Optional US dollars per million cache-read tokens. Defaults to
                `input_per_million` when omitted.
            max_output_tokens (int | Unset): Optional maximum output tokens for uncapped calls under a spend or token limit.
    """

    input_per_million: str
    output_per_million: str
    cache_read_per_million: str | Unset = UNSET
    max_output_tokens: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        input_per_million = self.input_per_million

        output_per_million = self.output_per_million

        cache_read_per_million = self.cache_read_per_million

        max_output_tokens = self.max_output_tokens

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "input_per_million": input_per_million,
                "output_per_million": output_per_million,
            }
        )
        if cache_read_per_million is not UNSET:
            field_dict["cache_read_per_million"] = cache_read_per_million
        if max_output_tokens is not UNSET:
            field_dict["max_output_tokens"] = max_output_tokens

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        input_per_million = d.pop("input_per_million")

        output_per_million = d.pop("output_per_million")

        cache_read_per_million = d.pop("cache_read_per_million", UNSET)

        max_output_tokens = d.pop("max_output_tokens", UNSET)

        custom_model_price = cls(
            input_per_million=input_per_million,
            output_per_million=output_per_million,
            cache_read_per_million=cache_read_per_million,
            max_output_tokens=max_output_tokens,
        )

        return custom_model_price
