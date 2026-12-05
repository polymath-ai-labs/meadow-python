from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GeminiModel")


@_attrs_define
class GeminiModel:
    """
    Attributes:
        name (str):
        base_model_id (str):
        display_name (str):
        supported_generation_methods (list[str]):
        output_token_limit (int | Unset): The model's output token limit from Meadow's catalog, or else from the
            provider's model list. Left out when neither holds it.
    """

    name: str
    base_model_id: str
    display_name: str
    supported_generation_methods: list[str]
    output_token_limit: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        base_model_id = self.base_model_id

        display_name = self.display_name

        supported_generation_methods = self.supported_generation_methods

        output_token_limit = self.output_token_limit

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "baseModelId": base_model_id,
                "displayName": display_name,
                "supportedGenerationMethods": supported_generation_methods,
            }
        )
        if output_token_limit is not UNSET:
            field_dict["outputTokenLimit"] = output_token_limit

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        base_model_id = d.pop("baseModelId")

        display_name = d.pop("displayName")

        supported_generation_methods = cast(list[str], d.pop("supportedGenerationMethods"))

        output_token_limit = d.pop("outputTokenLimit", UNSET)

        gemini_model = cls(
            name=name,
            base_model_id=base_model_id,
            display_name=display_name,
            supported_generation_methods=supported_generation_methods,
            output_token_limit=output_token_limit,
        )

        gemini_model.additional_properties = d
        return gemini_model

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
