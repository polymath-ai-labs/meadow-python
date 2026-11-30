from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="ModelRoutingMaxPrice")


@_attrs_define
class ModelRoutingMaxPrice:
    """The highest list price a provider may charge for the model, in US dollars per
    million tokens, as OpenRouter's `max_price` does
    (https://openrouter.ai/docs/guides/routing/provider-selection.md#max-price).
    A provider above either cap is skipped, and so is a provider with no list
    price in `GET /v1/pricing` (OpenRouter's own provider among them), since
    Meadow cannot tell it is under the cap. It filters by unit price and does not
    cap what the whole call costs: use a key's `limit` for that.

    When no provider is left, the call returns 404 `no_provider_under_max_price`
    and no provider is called. OpenRouter's `request`, `image` and `audio` caps
    return 400 naming the field: Meadow has no such prices.

        Attributes:
            prompt (float | str | Unset): Highest input price, US dollars per million tokens. A number, or a string holding
                one, as OpenRouter accepts both. Example: 1.
            completion (float | str | Unset): Highest output price, US dollars per million tokens. A number, or a string
                holding one. Example: 2.
    """

    prompt: float | str | Unset = UNSET
    completion: float | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        prompt: float | str | Unset
        if isinstance(self.prompt, Unset):
            prompt = UNSET
        else:
            prompt = self.prompt

        completion: float | str | Unset
        if isinstance(self.completion, Unset):
            completion = UNSET
        else:
            completion = self.completion

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if prompt is not UNSET:
            field_dict["prompt"] = prompt
        if completion is not UNSET:
            field_dict["completion"] = completion

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_prompt(data: object) -> float | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(float | str | Unset, data)

        prompt = _parse_prompt(d.pop("prompt", UNSET))

        def _parse_completion(data: object) -> float | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(float | str | Unset, data)

        completion = _parse_completion(d.pop("completion", UNSET))

        model_routing_max_price = cls(
            prompt=prompt,
            completion=completion,
        )

        return model_routing_max_price
