from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.model_format_param_rules import ModelFormatParamRules


T = TypeVar("T", bound="ModelParamRulesFormats")


@_attrs_define
class ModelParamRulesFormats:
    """The rules of each format this provider takes for the model.

    Attributes:
        chat_completions (ModelFormatParamRules | Unset):
        responses (ModelFormatParamRules | Unset):
        messages (ModelFormatParamRules | Unset):
        generate_content (ModelFormatParamRules | Unset):
    """

    chat_completions: ModelFormatParamRules | Unset = UNSET
    responses: ModelFormatParamRules | Unset = UNSET
    messages: ModelFormatParamRules | Unset = UNSET
    generate_content: ModelFormatParamRules | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        chat_completions: dict[str, Any] | Unset = UNSET
        if not isinstance(self.chat_completions, Unset):
            chat_completions = self.chat_completions.to_dict()

        responses: dict[str, Any] | Unset = UNSET
        if not isinstance(self.responses, Unset):
            responses = self.responses.to_dict()

        messages: dict[str, Any] | Unset = UNSET
        if not isinstance(self.messages, Unset):
            messages = self.messages.to_dict()

        generate_content: dict[str, Any] | Unset = UNSET
        if not isinstance(self.generate_content, Unset):
            generate_content = self.generate_content.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if chat_completions is not UNSET:
            field_dict["chat_completions"] = chat_completions
        if responses is not UNSET:
            field_dict["responses"] = responses
        if messages is not UNSET:
            field_dict["messages"] = messages
        if generate_content is not UNSET:
            field_dict["generate_content"] = generate_content

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.model_format_param_rules import ModelFormatParamRules  # noqa: PLC0415

        d = dict(src_dict)
        _chat_completions = d.pop("chat_completions", UNSET)
        chat_completions: ModelFormatParamRules | Unset
        if isinstance(_chat_completions, Unset):
            chat_completions = UNSET
        else:
            chat_completions = ModelFormatParamRules.from_dict(_chat_completions)

        _responses = d.pop("responses", UNSET)
        responses: ModelFormatParamRules | Unset
        if isinstance(_responses, Unset):
            responses = UNSET
        else:
            responses = ModelFormatParamRules.from_dict(_responses)

        _messages = d.pop("messages", UNSET)
        messages: ModelFormatParamRules | Unset
        if isinstance(_messages, Unset):
            messages = UNSET
        else:
            messages = ModelFormatParamRules.from_dict(_messages)

        _generate_content = d.pop("generate_content", UNSET)
        generate_content: ModelFormatParamRules | Unset
        if isinstance(_generate_content, Unset):
            generate_content = UNSET
        else:
            generate_content = ModelFormatParamRules.from_dict(_generate_content)

        model_param_rules_formats = cls(
            chat_completions=chat_completions,
            responses=responses,
            messages=messages,
            generate_content=generate_content,
        )

        model_param_rules_formats.additional_properties = d
        return model_param_rules_formats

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
