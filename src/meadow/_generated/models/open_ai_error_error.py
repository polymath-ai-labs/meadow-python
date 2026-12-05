from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.open_ai_error_error_type import OpenAIErrorErrorType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.attempt import Attempt
    from ..models.model_error_details import ModelErrorDetails


T = TypeVar("T", bound="OpenAIErrorError")


@_attrs_define
class OpenAIErrorError:
    """
    Attributes:
        message (str): A sentence for people. It can change, so do not match on it.
        type_ (OpenAIErrorErrorType): OpenAI's class for the failure: `invalid_request_error` for a 400, 401,
            403, 404, 405, 409, 413 or 422, `insufficient_quota` for a 402, `rate_limit_error` for a 429, `server_error`
            for a 500, 501 or 502, and `service_unavailable_error` for a 503.
        param (None | str): The request field or header at fault, or null. Set on most validation errors.
        code (None | str): Meadow's stable code for the specific failure, the same value as
            `error.code` on every other route. The Errors guide lists them.
        attempts (list[Attempt] | Unset): The providers Meadow tried for this request, in order. Present only when it
            tried at least one.
        details (ModelErrorDetails | Unset): The data of a code a caller acts on. `no_provider_meets_zdr` sets
            `excluded`.
            `parameter_unsupported_for_model` sets `model`, `provider`, `format`, and
            `allowed` and `use_instead` when they apply. `key_spend_tool_unbounded` sets
            `reason`.
        hint (str | Unset): The same value as `error.hint` on every other route, a fixed sentence per code saying what
            to do next. Meadow's addition.
        docs_url (str | Unset): The same value as `error.docs_url` on every other route, the link to the code in the
            Errors guide. Meadow's addition.
    """

    message: str
    type_: OpenAIErrorErrorType
    param: None | str
    code: None | str
    attempts: list[Attempt] | Unset = UNSET
    details: ModelErrorDetails | Unset = UNSET
    hint: str | Unset = UNSET
    docs_url: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        message = self.message

        type_ = self.type_.value

        param: None | str
        param = self.param

        code: None | str
        code = self.code

        attempts: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.attempts, Unset):
            attempts = []
            for attempts_item_data in self.attempts:
                attempts_item = attempts_item_data.to_dict()
                attempts.append(attempts_item)

        details: dict[str, Any] | Unset = UNSET
        if not isinstance(self.details, Unset):
            details = self.details.to_dict()

        hint = self.hint

        docs_url = self.docs_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "message": message,
                "type": type_,
                "param": param,
                "code": code,
            }
        )
        if attempts is not UNSET:
            field_dict["attempts"] = attempts
        if details is not UNSET:
            field_dict["details"] = details
        if hint is not UNSET:
            field_dict["hint"] = hint
        if docs_url is not UNSET:
            field_dict["docs_url"] = docs_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.attempt import Attempt  # noqa: PLC0415
        from ..models.model_error_details import ModelErrorDetails  # noqa: PLC0415

        d = dict(src_dict)
        message = d.pop("message")

        type_ = OpenAIErrorErrorType(d.pop("type"))

        def _parse_param(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        param = _parse_param(d.pop("param"))

        def _parse_code(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        code = _parse_code(d.pop("code"))

        _attempts = d.pop("attempts", UNSET)
        attempts: list[Attempt] | Unset = UNSET
        if _attempts is not UNSET:
            attempts = []
            for attempts_item_data in _attempts:
                attempts_item = Attempt.from_dict(attempts_item_data)

                attempts.append(attempts_item)

        _details = d.pop("details", UNSET)
        details: ModelErrorDetails | Unset
        if isinstance(_details, Unset):
            details = UNSET
        else:
            details = ModelErrorDetails.from_dict(_details)

        hint = d.pop("hint", UNSET)

        docs_url = d.pop("docs_url", UNSET)

        open_ai_error_error = cls(
            message=message,
            type_=type_,
            param=param,
            code=code,
            attempts=attempts,
            details=details,
            hint=hint,
            docs_url=docs_url,
        )

        open_ai_error_error.additional_properties = d
        return open_ai_error_error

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
