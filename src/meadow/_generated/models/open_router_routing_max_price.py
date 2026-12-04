from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="OpenRouterRoutingMaxPrice")


@_attrs_define
class OpenRouterRoutingMaxPrice:
    """The most an upstream provider may charge. `prompt` and `completion` are US dollars per million tokens, `request` per
    request and `image` per image. A number, or a string holding one.

        Attributes:
            prompt (float | str | Unset):
            completion (float | str | Unset):
            request (float | str | Unset):
            image (float | str | Unset):
    """

    prompt: float | str | Unset = UNSET
    completion: float | str | Unset = UNSET
    request: float | str | Unset = UNSET
    image: float | str | Unset = UNSET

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

        request: float | str | Unset
        if isinstance(self.request, Unset):
            request = UNSET
        else:
            request = self.request

        image: float | str | Unset
        if isinstance(self.image, Unset):
            image = UNSET
        else:
            image = self.image

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if prompt is not UNSET:
            field_dict["prompt"] = prompt
        if completion is not UNSET:
            field_dict["completion"] = completion
        if request is not UNSET:
            field_dict["request"] = request
        if image is not UNSET:
            field_dict["image"] = image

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

        def _parse_request(data: object) -> float | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(float | str | Unset, data)

        request = _parse_request(d.pop("request", UNSET))

        def _parse_image(data: object) -> float | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(float | str | Unset, data)

        image = _parse_image(d.pop("image", UNSET))

        open_router_routing_max_price = cls(
            prompt=prompt,
            completion=completion,
            request=request,
            image=image,
        )

        return open_router_routing_max_price
