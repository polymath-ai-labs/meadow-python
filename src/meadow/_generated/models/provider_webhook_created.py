from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.provider_webhook_object import ProviderWebhookObject
from ..models.provider_webhook_provider import ProviderWebhookProvider

T = TypeVar("T", bound="ProviderWebhookCreated")


@_attrs_define
class ProviderWebhookCreated:
    """A new receiver, with its secret.

    Attributes:
        object_ (ProviderWebhookObject): Always `provider_webhook`.
        id (str): The receiver's id.
        provider (ProviderWebhookProvider): The provider that sends to it.
        project_id (str): The project the receiver belongs to. Events for another project's sandboxes are not read.
        url (str): The address to register with the provider.
        created_at (datetime.datetime):
        secret (str): The signing secret to register with the provider. Shown only here.
    """

    object_: ProviderWebhookObject
    id: str
    provider: ProviderWebhookProvider
    project_id: str
    url: str
    created_at: datetime.datetime
    secret: str = _attrs_field(repr=False)
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        id = self.id

        provider = self.provider.value

        project_id = self.project_id

        url = self.url

        created_at = self.created_at.isoformat()

        secret = self.secret

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "id": id,
                "provider": provider,
                "project_id": project_id,
                "url": url,
                "created_at": created_at,
                "secret": secret,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        object_ = ProviderWebhookObject(d.pop("object"))

        id = d.pop("id")

        provider = ProviderWebhookProvider(d.pop("provider"))

        project_id = d.pop("project_id")

        url = d.pop("url")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        secret = d.pop("secret")

        provider_webhook_created = cls(
            object_=object_,
            id=id,
            provider=provider,
            project_id=project_id,
            url=url,
            created_at=created_at,
            secret=secret,
        )

        provider_webhook_created.additional_properties = d
        return provider_webhook_created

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
