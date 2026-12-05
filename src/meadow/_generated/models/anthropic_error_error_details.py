from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AnthropicErrorErrorDetails")


@_attrs_define
class AnthropicErrorErrorDetails:
    """Where Anthropic's format carries an error code.

    Attributes:
        error_code (str | Unset): The same value as `code`. The Anthropic SDKs expose it as `error_code`.
        model (str | Unset): For `parameter_unsupported_for_model`: the catalog model that cannot honour the field.
        provider (str | Unset): For `parameter_unsupported_for_model`: the provider of the refused attempt.
        format_ (str | Unset): For `parameter_unsupported_for_model`: the format the call would have been sent in.
        allowed (Any | Unset): For `parameter_unsupported_for_model`: the values the model takes (an array), or the
            range (an object with `min` and `max`).
        use_instead (str | Unset): For `parameter_unsupported_for_model`: the field or route to use instead.
        reason (str | Unset): For `key_spend_tool_unbounded`: why the server tool cannot be bounded, as
            `ModelErrorDetails.reason` lists.
    """

    error_code: str | Unset = UNSET
    model: str | Unset = UNSET
    provider: str | Unset = UNSET
    format_: str | Unset = UNSET
    allowed: Any | Unset = UNSET
    use_instead: str | Unset = UNSET
    reason: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        error_code = self.error_code

        model = self.model

        provider = self.provider

        format_ = self.format_

        allowed = self.allowed

        use_instead = self.use_instead

        reason = self.reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if error_code is not UNSET:
            field_dict["error_code"] = error_code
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
        if reason is not UNSET:
            field_dict["reason"] = reason

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        error_code = d.pop("error_code", UNSET)

        model = d.pop("model", UNSET)

        provider = d.pop("provider", UNSET)

        format_ = d.pop("format", UNSET)

        allowed = d.pop("allowed", UNSET)

        use_instead = d.pop("use_instead", UNSET)

        reason = d.pop("reason", UNSET)

        anthropic_error_error_details = cls(
            error_code=error_code,
            model=model,
            provider=provider,
            format_=format_,
            allowed=allowed,
            use_instead=use_instead,
            reason=reason,
        )

        anthropic_error_error_details.additional_properties = d
        return anthropic_error_error_details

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
