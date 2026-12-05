from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.anthropic_error_error_type import AnthropicErrorErrorType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.anthropic_error_error_details import AnthropicErrorErrorDetails
    from ..models.attempt import Attempt


T = TypeVar("T", bound="AnthropicErrorError")


@_attrs_define
class AnthropicErrorError:
    """
    Attributes:
        type_ (AnthropicErrorErrorType): Anthropic's class for the failure: `invalid_request_error` (400, 405,
            422), `authentication_error` (401), `billing_error` (402),
            `permission_error` (403),
            `not_found_error` (404), `conflict_error` (409), `request_too_large`
            (413), `rate_limit_error` (429) and `api_error` (500, 501, 502, 503).
        message (str): A sentence for people. It can change, so do not match on it.
        details (AnthropicErrorErrorDetails | Unset): Where Anthropic's format carries an error code.
        code (str | Unset): Meadow's stable code for the specific failure, the same value as
            `error.code` on every other route. The Errors guide lists them.
        param (str | Unset): The request field or header at fault, when there is one.
        attempts (list[Attempt] | Unset): The providers Meadow tried for this request, in order. Present only when it
            tried at least one.
        hint (str | Unset): The same value as `error.hint` on every other route, a fixed sentence per code saying what
            to do next. Meadow's addition.
        docs_url (str | Unset): The same value as `error.docs_url` on every other route, the link to the code in the
            Errors guide. Meadow's addition.
    """

    type_: AnthropicErrorErrorType
    message: str
    details: AnthropicErrorErrorDetails | Unset = UNSET
    code: str | Unset = UNSET
    param: str | Unset = UNSET
    attempts: list[Attempt] | Unset = UNSET
    hint: str | Unset = UNSET
    docs_url: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        message = self.message

        details: dict[str, Any] | Unset = UNSET
        if not isinstance(self.details, Unset):
            details = self.details.to_dict()

        code = self.code

        param = self.param

        attempts: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.attempts, Unset):
            attempts = []
            for attempts_item_data in self.attempts:
                attempts_item = attempts_item_data.to_dict()
                attempts.append(attempts_item)

        hint = self.hint

        docs_url = self.docs_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "message": message,
            }
        )
        if details is not UNSET:
            field_dict["details"] = details
        if code is not UNSET:
            field_dict["code"] = code
        if param is not UNSET:
            field_dict["param"] = param
        if attempts is not UNSET:
            field_dict["attempts"] = attempts
        if hint is not UNSET:
            field_dict["hint"] = hint
        if docs_url is not UNSET:
            field_dict["docs_url"] = docs_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.anthropic_error_error_details import AnthropicErrorErrorDetails  # noqa: PLC0415
        from ..models.attempt import Attempt  # noqa: PLC0415

        d = dict(src_dict)
        type_ = AnthropicErrorErrorType(d.pop("type"))

        message = d.pop("message")

        _details = d.pop("details", UNSET)
        details: AnthropicErrorErrorDetails | Unset
        if isinstance(_details, Unset):
            details = UNSET
        else:
            details = AnthropicErrorErrorDetails.from_dict(_details)

        code = d.pop("code", UNSET)

        param = d.pop("param", UNSET)

        _attempts = d.pop("attempts", UNSET)
        attempts: list[Attempt] | Unset = UNSET
        if _attempts is not UNSET:
            attempts = []
            for attempts_item_data in _attempts:
                attempts_item = Attempt.from_dict(attempts_item_data)

                attempts.append(attempts_item)

        hint = d.pop("hint", UNSET)

        docs_url = d.pop("docs_url", UNSET)

        anthropic_error_error = cls(
            type_=type_,
            message=message,
            details=details,
            code=code,
            param=param,
            attempts=attempts,
            hint=hint,
            docs_url=docs_url,
        )

        anthropic_error_error.additional_properties = d
        return anthropic_error_error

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
