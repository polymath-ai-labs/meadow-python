from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.model_param_rules_formats import ModelParamRulesFormats


T = TypeVar("T", bound="ModelParamRules")


@_attrs_define
class ModelParamRules:
    """What this model takes on this provider, by format, from the provider's docs
    and Meadow's live parameter sweep of 2026-12-04. Meadow applies the rules of
    the format a call is sent in: a call that Meadow converts (for example Chat
    Completions to a Claude model) is checked against the rules of the format it
    is converted to, with that format's field names, and an error names the
    caller's own field. A field that `params` does not list is passed through.

        Attributes:
            formats (ModelParamRulesFormats): The rules of each format this provider takes for the model.
            sources (list[str]): The provider docs and the live sweep the rules come from, each with the date it was read.
    """

    formats: ModelParamRulesFormats
    sources: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        formats = self.formats.to_dict()

        sources = self.sources

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "formats": formats,
                "sources": sources,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.model_param_rules_formats import ModelParamRulesFormats  # noqa: PLC0415

        d = dict(src_dict)
        formats = ModelParamRulesFormats.from_dict(d.pop("formats"))

        sources = cast(list[str], d.pop("sources"))

        model_param_rules = cls(
            formats=formats,
            sources=sources,
        )

        model_param_rules.additional_properties = d
        return model_param_rules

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
