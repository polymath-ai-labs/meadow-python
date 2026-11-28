from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.error_error_type import ErrorErrorType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.attempt import Attempt


T = TypeVar("T", bound="ErrorError")


@_attrs_define
class ErrorError:
    """
    Attributes:
        type_ (ErrorErrorType): The class of the failure.

            - `invalid_request`: the request is malformed or breaks a rule (400), or
              is too large (413).
            - `conflict`: the request is valid and the current state refuses it
              (409). Before 2026-11-24 a 409 used `invalid_request`.
            - `unauthorized`: the key is missing, unknown, revoked, or expired (401).
            - `forbidden`: the key's scope or limit does not allow this, or the
              project's routing is locked (403).
            - `not_found`: no such resource or route (404).
            - `no_provider_key`: no stored credential can serve this request (422).
            - `all_providers_failed`: every vendor in the route was tried (502).
            - `provider_error`: a vendor failed and no fallback was possible (502).
            - `rate_limited`: too many requests (429).
            - `insufficient_quota`: a dollar `limit` on the key, or on a key above
              it, is spent (402). The name is OpenAI's.
            - `unavailable`: a dependency Meadow needs is not set up (503).
            - `internal`: Meadow failed (500), or the feature is not set up (501).
        message (str): A sentence for people. It can change, so do not match on it.
        code (str | Unset): A stable name for the specific failure. Every Meadow error carries one.
            `type` stays the general class, and several codes share a type. Branch on
            `code` when you need to tell two failures of one type apart, for example
            `api_key_expired` from `api_key_revoked`. The full list is in the Errors
            guide. A new code can be added at any time, so treat a code you do not
            know as its `type`.

            A spent limit (`key_request_limit_exceeded`, `key_token_limit_exceeded`)
            stays a 403 and not a 429, so a client that retries a 429 does not resend
            a call a spent key can never make. A spent dollar `limit`
            (`key_spend_limit_exceeded`) is a 402 for the same reason.
        param (str | Unset): The request field, query parameter or header the error is about, when
            there is one. A nested field is written with dots, such as
            `credentials.api_key`. Set on most validation errors (400).
        attempts (list[Attempt] | Unset): The vendors Meadow tried for this request, in order. Present only when it
            tried at least one.
    """

    type_: ErrorErrorType
    message: str
    code: str | Unset = UNSET
    param: str | Unset = UNSET
    attempts: list[Attempt] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        message = self.message

        code = self.code

        param = self.param

        attempts: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.attempts, Unset):
            attempts = []
            for attempts_item_data in self.attempts:
                attempts_item = attempts_item_data.to_dict()
                attempts.append(attempts_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "message": message,
            }
        )
        if code is not UNSET:
            field_dict["code"] = code
        if param is not UNSET:
            field_dict["param"] = param
        if attempts is not UNSET:
            field_dict["attempts"] = attempts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.attempt import Attempt  # noqa: PLC0415

        d = dict(src_dict)
        type_ = ErrorErrorType(d.pop("type"))

        message = d.pop("message")

        code = d.pop("code", UNSET)

        param = d.pop("param", UNSET)

        _attempts = d.pop("attempts", UNSET)
        attempts: list[Attempt] | Unset = UNSET
        if _attempts is not UNSET:
            attempts = []
            for attempts_item_data in _attempts:
                attempts_item = Attempt.from_dict(attempts_item_data)

                attempts.append(attempts_item)

        error_error = cls(
            type_=type_,
            message=message,
            code=code,
            param=param,
            attempts=attempts,
        )

        error_error.additional_properties = d
        return error_error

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
