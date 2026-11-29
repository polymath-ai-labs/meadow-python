from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.model_routing import ModelRouting


T = TypeVar("T", bound="ProjectWriteRoutingModelsPerModel")


@_attrs_define
class ProjectWriteRoutingModelsPerModel:
    """Overrides for one model, keyed by model id. A field set here replaces the same project-wide field for that model."""

    additional_properties: dict[str, ModelRouting] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            field_dict[prop_name] = prop.to_dict()

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.model_routing import ModelRouting  # noqa: PLC0415

        d = dict(src_dict)
        project_write_routing_models_per_model = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional_property = ModelRouting.from_dict(prop_dict)

            additional_properties[prop_name] = additional_property

        project_write_routing_models_per_model.additional_properties = additional_properties
        return project_write_routing_models_per_model

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> ModelRouting:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: ModelRouting) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
