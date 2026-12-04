from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.model_format_param_rules_params import ModelFormatParamRulesParams


T = TypeVar("T", bound="ModelFormatParamRules")


@_attrs_define
class ModelFormatParamRules:
    """
    Attributes:
        output_cap_field (str): The output cap field the model takes in this format, such as
            `max_completion_tokens`. Another cap field is renamed to it.
        min_output_tokens (int): The smallest output cap the model takes. A smaller one gets 400
            `parameter_unsupported_for_model`.
        always_reasons (bool): The model reasons before it answers even when the call sends no reasoning
            field. Its reasoning counts against the output cap, so a small cap can end
            with no text at all. Send a cap of a few hundred tokens or more.
        params (ModelFormatParamRulesParams): The rule of each field the model restricts, by name. A dotted name is a
            field inside an object: `reasoning.effort` is `effort` in `reasoning`.
        reasoning_field (str | Unset): The field that controls reasoning in this format, such as `reasoning_effort`.
            Absent for a model that does not reason.
    """

    output_cap_field: str
    min_output_tokens: int
    always_reasons: bool
    params: ModelFormatParamRulesParams
    reasoning_field: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        output_cap_field = self.output_cap_field

        min_output_tokens = self.min_output_tokens

        always_reasons = self.always_reasons

        params = self.params.to_dict()

        reasoning_field = self.reasoning_field

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "output_cap_field": output_cap_field,
                "min_output_tokens": min_output_tokens,
                "always_reasons": always_reasons,
                "params": params,
            }
        )
        if reasoning_field is not UNSET:
            field_dict["reasoning_field"] = reasoning_field

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.model_format_param_rules_params import ModelFormatParamRulesParams  # noqa: PLC0415

        d = dict(src_dict)
        output_cap_field = d.pop("output_cap_field")

        min_output_tokens = d.pop("min_output_tokens")

        always_reasons = d.pop("always_reasons")

        params = ModelFormatParamRulesParams.from_dict(d.pop("params"))

        reasoning_field = d.pop("reasoning_field", UNSET)

        model_format_param_rules = cls(
            output_cap_field=output_cap_field,
            min_output_tokens=min_output_tokens,
            always_reasons=always_reasons,
            params=params,
            reasoning_field=reasoning_field,
        )

        model_format_param_rules.additional_properties = d
        return model_format_param_rules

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
