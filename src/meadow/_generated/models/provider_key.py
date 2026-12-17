from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.provider_slug import ProviderSlug
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.machine_provider_health import MachineProviderHealth
    from ..models.provider_bucket_grant import ProviderBucketGrant
    from ..models.provider_key_model_pricing import ProviderKeyModelPricing
    from ..models.provider_key_zdr import ProviderKeyZDR
    from ..models.workload_identity_grants import WorkloadIdentityGrants


T = TypeVar("T", bound="ProviderKey")


@_attrs_define
class ProviderKey:
    """A stored provider credential, without its secret. A key belongs to one project. A
    project holds up to 10 keys of each provider, each with a fixed `id` and a
    `name`. A project's keys of one provider are tried in `position` order on a model
    call.

        Attributes:
            provider (ProviderSlug): The name of a provider. Model providers and machine providers share one list.
                Model providers: `anthropic`, `openai`, `google`, `xai`, `azure`, `bedrock`,
                `vertex`, `openrouter`, `fireworks`, `deepseek`, `wafer`, `modalmodelapis`, `custom`, `fal`, `mistral`,
                `munito`, `luma`, `runanywhere`, `isoquant`, `openlake`, `meshapi`, `arcee`, `truefoundry`, `experientiallabs`,
                `dotwave`, `morse`, `tinfoil`, `replicate`, `morph`, `sail`, `openrelay`. Machine providers: `daytona`, `modal`,
                `e2b`, `blaxel`, `vercel`, `instabox`, `boat`, `primeintellect`, `munito`, `blacksmith`, `hyperbrowser`,
                `boxesdev`, `sail`, `openrelay`, `agent37`, `kernel`, `offstage`, `starsling`, `digitalocean`, `boxd`, `byoc`,
                `aws`, `gcp`, `runpod`, `lambda`, `beam`.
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
            last4 (str | Unset): The last four characters of the stored key (for `modal`, of the token id). Always `****`
                for `custom`.
            project_id (None | str | Unset): The project the key belongs to. Only that project's calls and machines use it.
                Null for a key whose project was deleted, which nothing uses.
            project_ids (list[str] | None | Unset): The older form of `project_id`, kept for one release: the key's project
                as a list of one. An empty list is a key whose project was deleted. Keys that served several projects before
                2026-12-01 were split into one key per project, with the same credential.
            verified_at (datetime.datetime | None | Unset): When Meadow last checked the credential against the provider.
                Unset for custom relay health checks.
            machine_health (MachineProviderHealth | Unset): What Meadow remembers about recent machine creates on this
                provider with this
                account's key. Present for machine providers (`daytona`, `modal`, `e2b`, `blaxel`, `vercel`, `instabox`, `boat`,
                `primeintellect`, `munito`, `blacksmith`, `hyperbrowser`, `boxesdev`, `sail`, `openrelay`, `agent37`, `kernel`,
                `offstage`, `starsling`, `digitalocean`, `boxd`, `byoc`, `aws`, `gcp`, `runpod`, `lambda`, `beam`) only. It is a
                circuit breaker.
                `closed`: the provider is tried in its usual place. `open`: it failed lately, so a
                create with another provider in its route tries the other one first, until
                `retry_at`. `half_open`: one create is trying it again, and that create's result
                closes it or opens it again. A provider opens after 3 failed creates in a row
                within 10 minutes (timeout or provider error), for 60 seconds, or after one quota,
                capacity or rate limit answer, for 30 seconds. A rejected key (401 or 403) does
                not count. An order the caller or the project set moves an open provider only
                on a hard signal: a quota or capacity answer, or the 3 failures in a row. A
                route with one provider is never reordered. Storing the key again clears it.
            zdr (ProviderKeyZDR | Unset): The key's standing under zero data retention (ZDR). Present on model provider
                keys while the feature flag `zero-data-retention` is on.
            allowed_provider_secrets (list[str] | Unset): The names of secrets in this key's provider account that a machine
                create on
                this key may name with `provider.options.modal.secrets`,
                `provider.options.daytona.secrets`, `provider.options.e2b.secrets` or
                `provider.options.offstage.secrets`. Empty, the default, allows none. Present
                on every key, empty unless set. Only a Modal, Daytona, E2B or Offstage key can
                hold names. Set it
                with `PATCH` (`owner` and `admin`). Replacing the key's credential empties it,
                since a new credential may reach another provider account. Meadow never
                creates, edits, lists or reads the secrets. Setting it is off for a new
                account: while it is off, a `PATCH` that sends it returns 403
                `feature_disabled`.
            allowed_provider_buckets (list[ProviderBucketGrant] | Unset): The buckets in this key's provider account that a
                machine create on this key may
                mount with `bucket_mounts`. Empty, the default, allows none. Present on every
                key, empty unless set. Only a Modal key can hold buckets. Set it with `PATCH`
                (`owner` and `admin`). Replacing the key's credential empties it. Setting it
                is off for a new account: while it is off, a `PATCH` that sends it returns
                403 `feature_disabled`.
            allowed_workload_identities (WorkloadIdentityGrants | Unset):
            model_pricing (None | ProviderKeyModelPricing | Unset): Declared per-alias token pricing on a `custom` key,
                mapping each alias (or
                `"*"` for the endpoint default) to its USD per million token rates. Omitted
                or null when unset.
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
    machine_health: MachineProviderHealth | Unset = UNSET
    zdr: ProviderKeyZDR | Unset = UNSET
    allowed_provider_secrets: list[str] | Unset = UNSET
    allowed_provider_buckets: list[ProviderBucketGrant] | Unset = UNSET
    allowed_workload_identities: WorkloadIdentityGrants | Unset = UNSET
    model_pricing: None | ProviderKeyModelPricing | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        from ..models.provider_key_model_pricing import ProviderKeyModelPricing  # noqa: PLC0415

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

        machine_health: dict[str, Any] | Unset = UNSET
        if not isinstance(self.machine_health, Unset):
            machine_health = self.machine_health.to_dict()

        zdr: dict[str, Any] | Unset = UNSET
        if not isinstance(self.zdr, Unset):
            zdr = self.zdr.to_dict()

        allowed_provider_secrets: list[str] | Unset = UNSET
        if not isinstance(self.allowed_provider_secrets, Unset):
            allowed_provider_secrets = self.allowed_provider_secrets

        allowed_provider_buckets: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.allowed_provider_buckets, Unset):
            allowed_provider_buckets = []
            for allowed_provider_buckets_item_data in self.allowed_provider_buckets:
                allowed_provider_buckets_item = allowed_provider_buckets_item_data.to_dict()
                allowed_provider_buckets.append(allowed_provider_buckets_item)

        allowed_workload_identities: dict[str, Any] | Unset = UNSET
        if not isinstance(self.allowed_workload_identities, Unset):
            allowed_workload_identities = self.allowed_workload_identities.to_dict()

        model_pricing: dict[str, Any] | None | Unset
        if isinstance(self.model_pricing, Unset):
            model_pricing = UNSET
        elif isinstance(self.model_pricing, ProviderKeyModelPricing):
            model_pricing = self.model_pricing.to_dict()
        else:
            model_pricing = self.model_pricing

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
        if machine_health is not UNSET:
            field_dict["machine_health"] = machine_health
        if zdr is not UNSET:
            field_dict["zdr"] = zdr
        if allowed_provider_secrets is not UNSET:
            field_dict["allowed_provider_secrets"] = allowed_provider_secrets
        if allowed_provider_buckets is not UNSET:
            field_dict["allowed_provider_buckets"] = allowed_provider_buckets
        if allowed_workload_identities is not UNSET:
            field_dict["allowed_workload_identities"] = allowed_workload_identities
        if model_pricing is not UNSET:
            field_dict["model_pricing"] = model_pricing

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.machine_provider_health import MachineProviderHealth  # noqa: PLC0415
        from ..models.provider_bucket_grant import ProviderBucketGrant  # noqa: PLC0415
        from ..models.provider_key_model_pricing import ProviderKeyModelPricing  # noqa: PLC0415
        from ..models.provider_key_zdr import ProviderKeyZDR  # noqa: PLC0415
        from ..models.workload_identity_grants import WorkloadIdentityGrants  # noqa: PLC0415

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

        _machine_health = d.pop("machine_health", UNSET)
        machine_health: MachineProviderHealth | Unset
        if isinstance(_machine_health, Unset):
            machine_health = UNSET
        else:
            machine_health = MachineProviderHealth.from_dict(_machine_health)

        _zdr = d.pop("zdr", UNSET)
        zdr: ProviderKeyZDR | Unset
        if isinstance(_zdr, Unset):
            zdr = UNSET
        else:
            zdr = ProviderKeyZDR.from_dict(_zdr)

        allowed_provider_secrets = cast(list[str], d.pop("allowed_provider_secrets", UNSET))

        _allowed_provider_buckets = d.pop("allowed_provider_buckets", UNSET)
        allowed_provider_buckets: list[ProviderBucketGrant] | Unset = UNSET
        if _allowed_provider_buckets is not UNSET:
            allowed_provider_buckets = []
            for allowed_provider_buckets_item_data in _allowed_provider_buckets:
                allowed_provider_buckets_item = ProviderBucketGrant.from_dict(allowed_provider_buckets_item_data)

                allowed_provider_buckets.append(allowed_provider_buckets_item)

        _allowed_workload_identities = d.pop("allowed_workload_identities", UNSET)
        allowed_workload_identities: WorkloadIdentityGrants | Unset
        if isinstance(_allowed_workload_identities, Unset):
            allowed_workload_identities = UNSET
        else:
            allowed_workload_identities = WorkloadIdentityGrants.from_dict(_allowed_workload_identities)

        def _parse_model_pricing(data: object) -> None | ProviderKeyModelPricing | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                model_pricing_type_0 = ProviderKeyModelPricing.from_dict(data)

                return model_pricing_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ProviderKeyModelPricing | Unset, data)

        model_pricing = _parse_model_pricing(d.pop("model_pricing", UNSET))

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
            machine_health=machine_health,
            zdr=zdr,
            allowed_provider_secrets=allowed_provider_secrets,
            allowed_provider_buckets=allowed_provider_buckets,
            allowed_workload_identities=allowed_workload_identities,
            model_pricing=model_pricing,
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
