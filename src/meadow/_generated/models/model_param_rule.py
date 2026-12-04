from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ModelParamRule")


@_attrs_define
class ModelParamRule:
    """What the model takes for one field. Every property is optional.

    Attributes:
        refused (bool | Unset): The model takes the field with no value.
        min_ (float | Unset): The smallest number the model takes, included.
        max_ (float | Unset): The largest number the model takes, included.
        values (list[str] | Unset): The forms the model takes, a string's value or an object's `type`. Letter case is
            ignored.
        refused_values (list[str] | Unset): Forms the model refuses, where the full set it takes is not known.
        translated_to (str | Unset): Meadow renames the field to this one, which means the same on this model
            and is the one the model takes. `x-meadow-translated-params` lists the
            rename. When both are set to different values the call gets 400.
        use_instead (str | Unset): The field or route to use instead of a refused field or value, such as `POST
            /v1/responses`.
        not_with (list[str] | Unset): Fields the model refuses together with this one.
        note (str | Unset): Why, in a sentence, usually the provider's own error.
    """

    refused: bool | Unset = UNSET
    min_: float | Unset = UNSET
    max_: float | Unset = UNSET
    values: list[str] | Unset = UNSET
    refused_values: list[str] | Unset = UNSET
    translated_to: str | Unset = UNSET
    use_instead: str | Unset = UNSET
    not_with: list[str] | Unset = UNSET
    note: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        refused = self.refused

        min_ = self.min_

        max_ = self.max_

        values: list[str] | Unset = UNSET
        if not isinstance(self.values, Unset):
            values = self.values

        refused_values: list[str] | Unset = UNSET
        if not isinstance(self.refused_values, Unset):
            refused_values = self.refused_values

        translated_to = self.translated_to

        use_instead = self.use_instead

        not_with: list[str] | Unset = UNSET
        if not isinstance(self.not_with, Unset):
            not_with = self.not_with

        note = self.note

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if refused is not UNSET:
            field_dict["refused"] = refused
        if min_ is not UNSET:
            field_dict["min"] = min_
        if max_ is not UNSET:
            field_dict["max"] = max_
        if values is not UNSET:
            field_dict["values"] = values
        if refused_values is not UNSET:
            field_dict["refused_values"] = refused_values
        if translated_to is not UNSET:
            field_dict["translated_to"] = translated_to
        if use_instead is not UNSET:
            field_dict["use_instead"] = use_instead
        if not_with is not UNSET:
            field_dict["not_with"] = not_with
        if note is not UNSET:
            field_dict["note"] = note

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        refused = d.pop("refused", UNSET)

        min_ = d.pop("min", UNSET)

        max_ = d.pop("max", UNSET)

        values = cast(list[str], d.pop("values", UNSET))

        refused_values = cast(list[str], d.pop("refused_values", UNSET))

        translated_to = d.pop("translated_to", UNSET)

        use_instead = d.pop("use_instead", UNSET)

        not_with = cast(list[str], d.pop("not_with", UNSET))

        note = d.pop("note", UNSET)

        model_param_rule = cls(
            refused=refused,
            min_=min_,
            max_=max_,
            values=values,
            refused_values=refused_values,
            translated_to=translated_to,
            use_instead=use_instead,
            not_with=not_with,
            note=note,
        )

        model_param_rule.additional_properties = d
        return model_param_rule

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
