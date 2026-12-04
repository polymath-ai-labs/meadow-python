from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.list_object import ListObject
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.model import Model
    from ..models.model_list_warning import ModelListWarning


T = TypeVar("T", bound="ModelList")


@_attrs_define
class ModelList:
    """
    Attributes:
        data (list[Model]): One entry per model. Empty when no stored key can serve any model.
        object_ (ListObject | Unset): Always `list`, as on OpenAI.
        has_more (bool | Unset): Always false. This list is not paged.
        warnings (list[ModelListWarning] | Unset): Only while `provider-model-lists` is on: one entry for each stored
            key
            whose own model list could not be read. The models that key's provider
            serves from the catalog are still listed. Absent when every list was read.
    """

    data: list[Model]
    object_: ListObject | Unset = UNSET
    has_more: bool | Unset = UNSET
    warnings: list[ModelListWarning] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        data = []
        for data_item_data in self.data:
            data_item = data_item_data.to_dict()
            data.append(data_item)

        object_: str | Unset = UNSET
        if not isinstance(self.object_, Unset):
            object_ = self.object_.value

        has_more = self.has_more

        warnings: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.warnings, Unset):
            warnings = []
            for warnings_item_data in self.warnings:
                warnings_item = warnings_item_data.to_dict()
                warnings.append(warnings_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "data": data,
            }
        )
        if object_ is not UNSET:
            field_dict["object"] = object_
        if has_more is not UNSET:
            field_dict["has_more"] = has_more
        if warnings is not UNSET:
            field_dict["warnings"] = warnings

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.model import Model  # noqa: PLC0415
        from ..models.model_list_warning import ModelListWarning  # noqa: PLC0415

        d = dict(src_dict)
        data = []
        _data = d.pop("data")
        for data_item_data in _data:
            data_item = Model.from_dict(data_item_data)

            data.append(data_item)

        _object_ = d.pop("object", UNSET)
        object_: ListObject | Unset
        if isinstance(_object_, Unset):
            object_ = UNSET
        else:
            object_ = ListObject(_object_)

        has_more = d.pop("has_more", UNSET)

        _warnings = d.pop("warnings", UNSET)
        warnings: list[ModelListWarning] | Unset = UNSET
        if _warnings is not UNSET:
            warnings = []
            for warnings_item_data in _warnings:
                warnings_item = ModelListWarning.from_dict(warnings_item_data)

                warnings.append(warnings_item)

        model_list = cls(
            data=data,
            object_=object_,
            has_more=has_more,
            warnings=warnings,
        )

        model_list.additional_properties = d
        return model_list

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
