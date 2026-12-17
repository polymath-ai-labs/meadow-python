from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.custom_api_key_credentials_auth import CustomApiKeyCredentialsAuth

T = TypeVar("T", bound="CustomApiKeyCredentials")


@_attrs_define
class CustomApiKeyCredentials:
    """
    Attributes:
        base_url (str):
        models (list[str]):
        auth (CustomApiKeyCredentialsAuth):
        api_key (str):
    """

    base_url: str
    models: list[str]
    auth: CustomApiKeyCredentialsAuth
    api_key: str = _attrs_field(repr=False)

    def to_dict(self) -> dict[str, Any]:
        base_url = self.base_url

        models = self.models

        auth = self.auth.value

        api_key = self.api_key

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "base_url": base_url,
                "models": models,
                "auth": auth,
                "api_key": api_key,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        base_url = d.pop("base_url")

        models = cast(list[str], d.pop("models"))

        auth = CustomApiKeyCredentialsAuth(d.pop("auth"))

        api_key = d.pop("api_key")

        custom_api_key_credentials = cls(
            base_url=base_url,
            models=models,
            auth=auth,
            api_key=api_key,
        )

        return custom_api_key_credentials
