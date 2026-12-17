from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.custom_relay_credentials_auth import CustomRelayCredentialsAuth
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.custom_relay_operations import CustomRelayOperations


T = TypeVar("T", bound="CustomRelayCredentials")


@_attrs_define
class CustomRelayCredentials:
    """
    Attributes:
        base_url (str): Only the approved relay origin is allowed.
        models (list[str]):
        auth (CustomRelayCredentialsAuth):
        kid (str):
        signing_key (str): A 32-byte key encoded in standard base64 and restricted to one project.
        operations (CustomRelayOperations | Unset): Map aliases from `models` to the operations each may serve. An alias
            without
            an entry accepts `responses` only. If its name contains `opus` in any case,
            the default is `chat_completions` and `messages` instead.
    """

    base_url: str
    models: list[str]
    auth: CustomRelayCredentialsAuth
    kid: str
    signing_key: str = _attrs_field(repr=False)
    operations: CustomRelayOperations | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        base_url = self.base_url

        models = self.models

        auth = self.auth.value

        kid = self.kid

        signing_key = self.signing_key

        operations: dict[str, Any] | Unset = UNSET
        if not isinstance(self.operations, Unset):
            operations = self.operations.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "base_url": base_url,
                "models": models,
                "auth": auth,
                "kid": kid,
                "signing_key": signing_key,
            }
        )
        if operations is not UNSET:
            field_dict["operations"] = operations

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.custom_relay_operations import CustomRelayOperations  # noqa: PLC0415

        d = dict(src_dict)
        base_url = d.pop("base_url")

        models = cast(list[str], d.pop("models"))

        auth = CustomRelayCredentialsAuth(d.pop("auth"))

        kid = d.pop("kid")

        signing_key = d.pop("signing_key")

        _operations = d.pop("operations", UNSET)
        operations: CustomRelayOperations | Unset
        if isinstance(_operations, Unset):
            operations = UNSET
        else:
            operations = CustomRelayOperations.from_dict(_operations)

        custom_relay_credentials = cls(
            base_url=base_url,
            models=models,
            auth=auth,
            kid=kid,
            signing_key=signing_key,
            operations=operations,
        )

        return custom_relay_credentials
