from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.open_ai_error_error import OpenAIErrorError


T = TypeVar("T", bound="OpenAIError")


@_attrs_define
class OpenAIError:
    """An error in OpenAI's envelope, `{"error": {"message", "type", "param", "code"}}`.
    The OpenAI SDKs pick the error class from the HTTP status and expose these four
    fields. `attempts`, `details`, `hint`, `docs_url` and `request_id` are Meadow's
    additions, which the SDKs keep in the error's `body`.

        Attributes:
            error (OpenAIErrorError):
            request_id (str | Unset): The same id as the `x-request-id` response header. The OpenAI SDKs read the header.
    """

    error: OpenAIErrorError
    request_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        error = self.error.to_dict()

        request_id = self.request_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "error": error,
            }
        )
        if request_id is not UNSET:
            field_dict["request_id"] = request_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.open_ai_error_error import OpenAIErrorError  # noqa: PLC0415

        d = dict(src_dict)
        error = OpenAIErrorError.from_dict(d.pop("error"))

        request_id = d.pop("request_id", UNSET)

        open_ai_error = cls(
            error=error,
            request_id=request_id,
        )

        open_ai_error.additional_properties = d
        return open_ai_error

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
