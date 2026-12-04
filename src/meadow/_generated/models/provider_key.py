from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.provider_slug import ProviderSlug
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.sandbox_provider_health import SandboxProviderHealth


T = TypeVar("T", bound="ProviderKey")


@_attrs_define
class ProviderKey:
    """A stored vendor credential, without its secret. A key belongs to one project. A
    project holds up to 10 keys of each provider, each with a fixed `id` and a
    `name`. A project's keys of one provider are tried in `position` order on a model
    call.

        Attributes:
            provider (ProviderSlug): The name of a vendor. Model providers and sandbox providers share one list.
                Model providers: `anthropic`, `openai`, `google`, `xai`, `azure`, `bedrock`,
                `vertex`, `openrouter`, `fireworks`, `deepseek`. Sandbox providers: `daytona`, `modal`, `e2b`, `blaxel`,
                `vercel`, `instabox`, `boat`, `primeintellect`.
            created_at (datetime.datetime): When a credential for this provider was first stored. Replacing it does not
                change this.
            id (str | Unset): The key's fixed id. A rename does not change it. Project routing stores it.
            name (str | Unset): The key's name, unique among its provider's keys in its project: 1 to 64 of `a-z`, `0-9`,
                `_` and `-`. Another project may have a key of the same name. The key every account had before keys were named
                is `default`. Name a key in routing as `provider:name`.
            position (int | Unset): Where the key comes among its provider's keys in its project, from 1. Keys are tried in
                this order. The provider-level routes (`PUT`, `DELETE` and `POST .../verify` on `/v1/provider-keys/{provider}`)
                act on the key at position 1.
            disabled (bool | Unset): A disabled key serves no call.
            allowed_models (list[str] | None | Unset): The models the key may serve, written as in a Meadow key's
                `allowed_models`. Null means every model.
            last4 (str | Unset): The last four characters of the stored key (for `modal`, of the token id).
            project_id (None | str | Unset): The project the key belongs to. Only that project's calls and sandboxes use it.
                Null for a key whose project was deleted, which nothing uses.
            project_ids (list[str] | None | Unset): The older form of `project_id`, kept for one release: the key's project
                as a list of one. An empty list is a key whose project was deleted. Keys that served several projects before
                2026-12-01 were split into one key per project, with the same credential.
            verified_at (datetime.datetime | None | Unset): When Meadow last checked the credential against the vendor.
            sandbox_health (SandboxProviderHealth | Unset): What Meadow remembers about recent sandbox creates on this
                provider with this
                account's key. Present for sandbox providers (`daytona`, `modal`, `e2b`, `blaxel`, `vercel`, `instabox`, `boat`,
                `primeintellect`) only. It is a circuit breaker.
                `closed`: the provider is tried in its usual place. `open`: it failed lately, so a
                create with another provider in its route tries the other one first, until
                `retry_at`. `half_open`: one create is trying it again, and that create's result
                closes it or opens it again. A provider opens after 3 failed creates in a row
                within 10 minutes (timeout or vendor error), for 60 seconds, or after one quota,
                capacity or rate limit answer, for 30 seconds. A rejected key (401 or 403) does
                not count. An order the caller or the project set moves an open provider only
                on a hard signal: a quota or capacity answer, or the 3 failures in a row. A
                route with one provider is never reordered. Storing the key again clears it.
    """

    provider: ProviderSlug
    created_at: datetime.datetime
    id: str | Unset = UNSET
    name: str | Unset = UNSET
    position: int | Unset = UNSET
    disabled: bool | Unset = UNSET
    allowed_models: list[str] | None | Unset = UNSET
    last4: str | Unset = UNSET
    project_id: None | str | Unset = UNSET
    project_ids: list[str] | None | Unset = UNSET
    verified_at: datetime.datetime | None | Unset = UNSET
    sandbox_health: SandboxProviderHealth | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        provider = self.provider.value

        created_at = self.created_at.isoformat()

        id = self.id

        name = self.name

        position = self.position

        disabled = self.disabled

        allowed_models: list[str] | None | Unset
        if isinstance(self.allowed_models, Unset):
            allowed_models = UNSET
        elif isinstance(self.allowed_models, list):
            allowed_models = self.allowed_models

        else:
            allowed_models = self.allowed_models

        last4 = self.last4

        project_id: None | str | Unset
        if isinstance(self.project_id, Unset):
            project_id = UNSET
        else:
            project_id = self.project_id

        project_ids: list[str] | None | Unset
        if isinstance(self.project_ids, Unset):
            project_ids = UNSET
        elif isinstance(self.project_ids, list):
            project_ids = self.project_ids

        else:
            project_ids = self.project_ids

        verified_at: None | str | Unset
        if isinstance(self.verified_at, Unset):
            verified_at = UNSET
        elif isinstance(self.verified_at, datetime.datetime):
            verified_at = self.verified_at.isoformat()
        else:
            verified_at = self.verified_at

        sandbox_health: dict[str, Any] | Unset = UNSET
        if not isinstance(self.sandbox_health, Unset):
            sandbox_health = self.sandbox_health.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "provider": provider,
                "created_at": created_at,
            }
        )
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if position is not UNSET:
            field_dict["position"] = position
        if disabled is not UNSET:
            field_dict["disabled"] = disabled
        if allowed_models is not UNSET:
            field_dict["allowed_models"] = allowed_models
        if last4 is not UNSET:
            field_dict["last4"] = last4
        if project_id is not UNSET:
            field_dict["project_id"] = project_id
        if project_ids is not UNSET:
            field_dict["project_ids"] = project_ids
        if verified_at is not UNSET:
            field_dict["verified_at"] = verified_at
        if sandbox_health is not UNSET:
            field_dict["sandbox_health"] = sandbox_health

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.sandbox_provider_health import SandboxProviderHealth  # noqa: PLC0415

        d = dict(src_dict)
        provider = ProviderSlug(d.pop("provider"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        position = d.pop("position", UNSET)

        disabled = d.pop("disabled", UNSET)

        def _parse_allowed_models(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                allowed_models_type_0 = cast(list[str], data)

                return allowed_models_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        allowed_models = _parse_allowed_models(d.pop("allowed_models", UNSET))

        last4 = d.pop("last4", UNSET)

        def _parse_project_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        project_id = _parse_project_id(d.pop("project_id", UNSET))

        def _parse_project_ids(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                project_ids_type_0 = cast(list[str], data)

                return project_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        project_ids = _parse_project_ids(d.pop("project_ids", UNSET))

        def _parse_verified_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                verified_at_type_0 = datetime.datetime.fromisoformat(data)

                return verified_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        verified_at = _parse_verified_at(d.pop("verified_at", UNSET))

        _sandbox_health = d.pop("sandbox_health", UNSET)
        sandbox_health: SandboxProviderHealth | Unset
        if isinstance(_sandbox_health, Unset):
            sandbox_health = UNSET
        else:
            sandbox_health = SandboxProviderHealth.from_dict(_sandbox_health)

        provider_key = cls(
            provider=provider,
            created_at=created_at,
            id=id,
            name=name,
            position=position,
            disabled=disabled,
            allowed_models=allowed_models,
            last4=last4,
            project_id=project_id,
            project_ids=project_ids,
            verified_at=verified_at,
            sandbox_health=sandbox_health,
        )

        provider_key.additional_properties = d
        return provider_key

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
