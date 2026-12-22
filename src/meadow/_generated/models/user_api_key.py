from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.personal_api_key_provider import PersonalAPIKeyProvider

T = TypeVar("T", bound="UserAPIKey")


@_attrs_define
class UserAPIKey:
    """Metadata for one of your stored personal model provider API keys, without the secret.

    Attributes:
        id (str): Immutable personal API key id (`uak_...`).
        provider (PersonalAPIKeyProvider): Model provider slug supported for personal user API keys.
        name (str): Personal API key name (1 to 64 of a-z, 0-9, `_` and `-`).
        last4 (str): Last four characters of the API key or access key id, or empty for Vertex service accounts.
        created_by_user_id (str): The person who owns this personal API key.
        created_at (datetime.datetime): When this key was first stored.
        updated_at (datetime.datetime): When this key was last stored or replaced.
    """

    id: str
    provider: PersonalAPIKeyProvider
    name: str
    last4: str
    created_by_user_id: str
    created_at: datetime.datetime
    updated_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        provider = self.provider.value

        name = self.name

        last4 = self.last4

        created_by_user_id = self.created_by_user_id

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "provider": provider,
                "name": name,
                "last4": last4,
                "created_by_user_id": created_by_user_id,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        provider = PersonalAPIKeyProvider(d.pop("provider"))

        name = d.pop("name")

        last4 = d.pop("last4")

        created_by_user_id = d.pop("created_by_user_id")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        user_api_key = cls(
            id=id,
            provider=provider,
            name=name,
            last4=last4,
            created_by_user_id=created_by_user_id,
            created_at=created_at,
            updated_at=updated_at,
        )

        user_api_key.additional_properties = d
        return user_api_key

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
