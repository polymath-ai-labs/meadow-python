from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.provider_slug import ProviderSlug

T = TypeVar("T", bound="ModelListWarning")


@_attrs_define
class ModelListWarning:
    """A stored provider key whose own model list could not be read.

    Attributes:
        provider (ProviderSlug): The name of a provider. Model providers and sandbox providers share one list.
            Model providers: `anthropic`, `openai`, `google`, `xai`, `azure`, `bedrock`,
            `vertex`, `openrouter`, `fireworks`, `deepseek`. Sandbox providers: `daytona`, `modal`, `e2b`, `blaxel`,
            `vercel`, `instabox`, `boat`, `primeintellect`.
        key (str): The name of the provider key.
        message (str): Why, such as `timed out` or `answered HTTP 401`. It never holds the key or the provider's answer.
    """

    provider: ProviderSlug
    key: str
    message: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        provider = self.provider.value

        key = self.key

        message = self.message

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "provider": provider,
                "key": key,
                "message": message,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        provider = ProviderSlug(d.pop("provider"))

        key = d.pop("key")

        message = d.pop("message")

        model_list_warning = cls(
            provider=provider,
            key=key,
            message=message,
        )

        model_list_warning.additional_properties = d
        return model_list_warning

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
