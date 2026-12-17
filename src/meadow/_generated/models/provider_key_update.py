from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.provider_bucket_grant import ProviderBucketGrant
    from ..models.provider_key_update_model_pricing import ProviderKeyUpdateModelPricing
    from ..models.workload_identity_grants import WorkloadIdentityGrants


T = TypeVar("T", bound="ProviderKeyUpdate")


@_attrs_define
class ProviderKeyUpdate:
    """A change to a named key that needs no credential. A field left out is left as it is.

    Attributes:
        name (str | Unset): A new name. Routing keeps working, since projects store the key's id.
        disabled (bool | Unset):
        project_ids (list[str] | None | Unset): Accepted only as the key's own project, for clients written before
            `project_id`. A key cannot move between projects: add a key in the other project instead. Null, an empty list,
            another project and more than one project return 400.
        allowed_models (list[str] | None | Unset): Null lets the key serve every model.
        position (int | Unset):
        allowed_provider_secrets (list[str] | Unset): Replaces the names of secrets in the key's provider account that
            machine creates
            on this key may name: 1 to 64 of letters, digits, `.`, `_` and `-` each, at
            most 50. An empty list allows none. Only for a `modal`, `daytona`, `e2b` or `offstage` key.
            Writes an audit entry `provider_key.secrets_changed`. Behind the feature flag
            `provider-named-secrets`, off by default: while it is off, a `PATCH` that
            sends this field returns 403 `feature_disabled`. An `e2b` key also needs the
            flag `sandbox-egress-secrets-extras`.
        allowed_provider_buckets (list[ProviderBucketGrant] | Unset): Replaces the buckets in the key's provider account
            that machine creates on this
            key may mount, at most 50, each once. An empty list allows none. Only for a
            `modal` key. Writes an audit entry `provider_key.buckets_changed`. Behind the
            feature flag `bucket-mounts`, off by default: while it is off, a `PATCH` that
            sends this field returns 403 `feature_disabled`.
        allowed_workload_identities (WorkloadIdentityGrants | Unset):
        model_pricing (None | ProviderKeyUpdateModelPricing | Unset): Replaces declared per-alias token pricing for a
            `custom` key without
            resending credentials. Map each configured alias (or `"*"` for an endpoint
            default) to its USD per million token rates. Send `null` to clear declared
            pricing so calls under a dollar limit or hard budget fail closed with 403
            `key_spend_price_unknown`. Writes an audit entry
            `provider_key.pricing_changed`.
    """

    name: str | Unset = UNSET
    disabled: bool | Unset = UNSET
    project_ids: list[str] | None | Unset = UNSET
    allowed_models: list[str] | None | Unset = UNSET
    position: int | Unset = UNSET
    allowed_provider_secrets: list[str] | Unset = UNSET
    allowed_provider_buckets: list[ProviderBucketGrant] | Unset = UNSET
    allowed_workload_identities: WorkloadIdentityGrants | Unset = UNSET
    model_pricing: None | ProviderKeyUpdateModelPricing | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        from ..models.provider_key_update_model_pricing import ProviderKeyUpdateModelPricing  # noqa: PLC0415

        name = self.name

        disabled = self.disabled

        project_ids: list[str] | None | Unset
        if isinstance(self.project_ids, Unset):
            project_ids = UNSET
        elif isinstance(self.project_ids, list):
            project_ids = self.project_ids

        else:
            project_ids = self.project_ids

        allowed_models: list[str] | None | Unset
        if isinstance(self.allowed_models, Unset):
            allowed_models = UNSET
        elif isinstance(self.allowed_models, list):
            allowed_models = self.allowed_models

        else:
            allowed_models = self.allowed_models

        position = self.position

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
        elif isinstance(self.model_pricing, ProviderKeyUpdateModelPricing):
            model_pricing = self.model_pricing.to_dict()
        else:
            model_pricing = self.model_pricing

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if disabled is not UNSET:
            field_dict["disabled"] = disabled
        if project_ids is not UNSET:
            field_dict["project_ids"] = project_ids
        if allowed_models is not UNSET:
            field_dict["allowed_models"] = allowed_models
        if position is not UNSET:
            field_dict["position"] = position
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
        from ..models.provider_bucket_grant import ProviderBucketGrant  # noqa: PLC0415
        from ..models.provider_key_update_model_pricing import ProviderKeyUpdateModelPricing  # noqa: PLC0415
        from ..models.workload_identity_grants import WorkloadIdentityGrants  # noqa: PLC0415

        d = dict(src_dict)
        name = d.pop("name", UNSET)

        disabled = d.pop("disabled", UNSET)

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

        position = d.pop("position", UNSET)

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

        def _parse_model_pricing(data: object) -> None | ProviderKeyUpdateModelPricing | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                model_pricing_type_0 = ProviderKeyUpdateModelPricing.from_dict(data)

                return model_pricing_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ProviderKeyUpdateModelPricing | Unset, data)

        model_pricing = _parse_model_pricing(d.pop("model_pricing", UNSET))

        provider_key_update = cls(
            name=name,
            disabled=disabled,
            project_ids=project_ids,
            allowed_models=allowed_models,
            position=position,
            allowed_provider_secrets=allowed_provider_secrets,
            allowed_provider_buckets=allowed_provider_buckets,
            allowed_workload_identities=allowed_workload_identities,
            model_pricing=model_pricing,
        )

        provider_key_update.additional_properties = d
        return provider_key_update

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
