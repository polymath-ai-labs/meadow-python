from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.user_api_key_put_credentials import UserAPIKeyPutCredentials


T = TypeVar("T", bound="UserAPIKeyPut")


@_attrs_define
class UserAPIKeyPut:
    """Store or replace a personal model provider API key. Unknown fields return 400.

    Attributes:
        credentials (str | UserAPIKeyPutCredentials): Plain API key string for single-key providers (`anthropic`,
            `openai`, `google`,
            `openrouter`, `xai`, `deepseek`) or a structured JSON credentials object
            matching Meadow's provider credential schema (required for `vertex`, `bedrock`,
            and `azure`). Never returned.
        create_only (bool | Unset): When true, return 409 `conflict` if a key already exists under this provider and
            name. Cannot be combined with `expected_updated_at`.
        expected_updated_at (datetime.datetime | Unset): When set, replace only if `updated_at` matches this timestamp.
            Returns 409 `conflict` otherwise. Cannot be combined with `create_only`.
    """

    credentials: str | UserAPIKeyPutCredentials = _attrs_field(repr=False)
    create_only: bool | Unset = UNSET
    expected_updated_at: datetime.datetime | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.user_api_key_put_credentials import UserAPIKeyPutCredentials  # noqa: PLC0415

        credentials: dict[str, Any] | str
        if isinstance(self.credentials, UserAPIKeyPutCredentials):
            credentials = self.credentials.to_dict()
        else:
            credentials = self.credentials

        create_only = self.create_only

        expected_updated_at: str | Unset = UNSET
        if not isinstance(self.expected_updated_at, Unset):
            expected_updated_at = self.expected_updated_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "credentials": credentials,
            }
        )
        if create_only is not UNSET:
            field_dict["create_only"] = create_only
        if expected_updated_at is not UNSET:
            field_dict["expected_updated_at"] = expected_updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.user_api_key_put_credentials import UserAPIKeyPutCredentials  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_credentials(data: object) -> str | UserAPIKeyPutCredentials:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                credentials_type_1 = UserAPIKeyPutCredentials.from_dict(data)

                return credentials_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(str | UserAPIKeyPutCredentials, data)

        credentials = _parse_credentials(d.pop("credentials"))

        create_only = d.pop("create_only", UNSET)

        _expected_updated_at = d.pop("expected_updated_at", UNSET)
        expected_updated_at: datetime.datetime | Unset
        if isinstance(_expected_updated_at, Unset):
            expected_updated_at = UNSET
        else:
            expected_updated_at = datetime.datetime.fromisoformat(_expected_updated_at)

        user_api_key_put = cls(
            credentials=credentials,
            create_only=create_only,
            expected_updated_at=expected_updated_at,
        )

        return user_api_key_put
