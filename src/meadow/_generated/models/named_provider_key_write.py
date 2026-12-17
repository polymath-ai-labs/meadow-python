from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.named_provider_key_write_credentials import NamedProviderKeyWriteCredentials
    from ..models.named_provider_key_write_model_pricing import NamedProviderKeyWriteModelPricing


T = TypeVar("T", bound="NamedProviderKeyWrite")


@_attrs_define
class NamedProviderKeyWrite:
    """A credential to store under a key name, with its settings. The fields are
    those of `ProviderKeyWrite`, plus the settings below. On a replace, a setting
    left out keeps its value.

        Attributes:
            credentials (NamedProviderKeyWriteCredentials): The provider credential. Its fields depend on the provider, as
                on `PUT /v1/provider-keys/{provider}`.
            project_id (str | Unset): The project the key belongs to, as on `PUT /v1/provider-keys/{provider}`.
            project_ids (list[str] | None | Unset): The older form of `project_id`, a list of one. Send one of the two.
            allowed_models (list[str] | None | Unset): The models the key may serve. Null means every model. Left out keeps
                the value on a replace and means every model on a create.
            disabled (bool | Unset): True stores the key switched off.
            position (int | Unset): Where to put the key among its provider's keys. A new key goes last when this is left
                out.
            model_pricing (NamedProviderKeyWriteModelPricing | None | Unset): Optional declared per-alias token pricing for
                `custom` keys only. Map each
                configured alias (or `"*"` for an endpoint default) to its USD per million
                token rates. Omitting this field or sending `null` leaves pricing unset, so
                calls under a dollar limit or hard budget fail closed with 403
                `key_spend_price_unknown`. On a replace, omitting `model_pricing` clears
                any earlier declared pricing.
    """

    credentials: NamedProviderKeyWriteCredentials = _attrs_field(repr=False)
    project_id: str | Unset = UNSET
    project_ids: list[str] | None | Unset = UNSET
    allowed_models: list[str] | None | Unset = UNSET
    disabled: bool | Unset = UNSET
    position: int | Unset = UNSET
    model_pricing: NamedProviderKeyWriteModelPricing | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        from ..models.named_provider_key_write_model_pricing import NamedProviderKeyWriteModelPricing  # noqa: PLC0415

        credentials = self.credentials.to_dict()

        project_id = self.project_id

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

        disabled = self.disabled

        position = self.position

        model_pricing: dict[str, Any] | None | Unset
        if isinstance(self.model_pricing, Unset):
            model_pricing = UNSET
        elif isinstance(self.model_pricing, NamedProviderKeyWriteModelPricing):
            model_pricing = self.model_pricing.to_dict()
        else:
            model_pricing = self.model_pricing

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "credentials": credentials,
            }
        )
        if project_id is not UNSET:
            field_dict["project_id"] = project_id
        if project_ids is not UNSET:
            field_dict["project_ids"] = project_ids
        if allowed_models is not UNSET:
            field_dict["allowed_models"] = allowed_models
        if disabled is not UNSET:
            field_dict["disabled"] = disabled
        if position is not UNSET:
            field_dict["position"] = position
        if model_pricing is not UNSET:
            field_dict["model_pricing"] = model_pricing

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.named_provider_key_write_credentials import NamedProviderKeyWriteCredentials  # noqa: PLC0415
        from ..models.named_provider_key_write_model_pricing import NamedProviderKeyWriteModelPricing  # noqa: PLC0415

        d = dict(src_dict)
        credentials = NamedProviderKeyWriteCredentials.from_dict(d.pop("credentials"))

        project_id = d.pop("project_id", UNSET)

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

        disabled = d.pop("disabled", UNSET)

        position = d.pop("position", UNSET)

        def _parse_model_pricing(data: object) -> NamedProviderKeyWriteModelPricing | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                model_pricing_type_0 = NamedProviderKeyWriteModelPricing.from_dict(data)

                return model_pricing_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(NamedProviderKeyWriteModelPricing | None | Unset, data)

        model_pricing = _parse_model_pricing(d.pop("model_pricing", UNSET))

        named_provider_key_write = cls(
            credentials=credentials,
            project_id=project_id,
            project_ids=project_ids,
            allowed_models=allowed_models,
            disabled=disabled,
            position=position,
            model_pricing=model_pricing,
        )

        named_provider_key_write.additional_properties = d
        return named_provider_key_write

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
