from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.anthropic_error_type import AnthropicErrorType

if TYPE_CHECKING:
    from ..models.anthropic_error_error import AnthropicErrorError


T = TypeVar("T", bound="AnthropicError")


@_attrs_define
class AnthropicError:
    """An error in Anthropic's envelope,
    `{"type": "error", "error": {"type", "message"}, "request_id"}`. The Anthropic
    SDKs pick the error class from the HTTP status and expose `error.type` as
    `type` and `error.details.error_code` as `error_code`. `code`, `param`,
    `attempts`, `hint` and `docs_url` inside `error` are Meadow's additions.

        Attributes:
            type_ (AnthropicErrorType):
            request_id (None | str): The same id as the `request-id` and `x-request-id` response headers.
            error (AnthropicErrorError):
    """

    type_: AnthropicErrorType
    request_id: None | str
    error: AnthropicErrorError
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        request_id: None | str
        request_id = self.request_id

        error = self.error.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "request_id": request_id,
                "error": error,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.anthropic_error_error import AnthropicErrorError  # noqa: PLC0415

        d = dict(src_dict)
        type_ = AnthropicErrorType(d.pop("type"))

        def _parse_request_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        request_id = _parse_request_id(d.pop("request_id"))

        error = AnthropicErrorError.from_dict(d.pop("error"))

        anthropic_error = cls(
            type_=type_,
            request_id=request_id,
            error=error,
        )

        anthropic_error.additional_properties = d
        return anthropic_error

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
