from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.pricing_tool_tool import PricingToolTool
from ..types import UNSET, Unset

T = TypeVar("T", bound="PricingTool")


@_attrs_define
class PricingTool:
    """The price of one unit of a provider's server tool, in US dollars. `web_search` is
    one search, for every model of the provider. `google_search` is one Google Search
    grounding query, for the models in `models` only; it is charged in full, with no
    free allowance taken off. The xAI rows price one unit of xAI's tools:
    `web_search` and `code_execution` one call, `x_search_post` one X post fetched,
    `x_search_profile` one X profile fetched, and `collections_search` one
    collections search call. Meadow uses the xAI rows only for an xAI call that
    reports no cost of its own, and only while settling xAI calls from xAI's
    reported cost is on for the account. It is off for a new account.

        Attributes:
            provider (str):  Example: anthropic.
            tool (PricingToolTool):  Example: web_search.
            per_request (str):  Example: 0.01.
            source (str):
            checked (datetime.date):
            confirmed (bool):
            models (list[str] | Unset): The models a `google_search` price applies to. Left out on `web_search`.
    """

    provider: str
    tool: PricingToolTool
    per_request: str
    source: str
    checked: datetime.date
    confirmed: bool
    models: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        provider = self.provider

        tool = self.tool.value

        per_request = self.per_request

        source = self.source

        checked = self.checked.isoformat()

        confirmed = self.confirmed

        models: list[str] | Unset = UNSET
        if not isinstance(self.models, Unset):
            models = self.models

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "provider": provider,
                "tool": tool,
                "per_request": per_request,
                "source": source,
                "checked": checked,
                "confirmed": confirmed,
            }
        )
        if models is not UNSET:
            field_dict["models"] = models

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        provider = d.pop("provider")

        tool = PricingToolTool(d.pop("tool"))

        per_request = d.pop("per_request")

        source = d.pop("source")

        checked = datetime.date.fromisoformat(d.pop("checked"))

        confirmed = d.pop("confirmed")

        models = cast(list[str], d.pop("models", UNSET))

        pricing_tool = cls(
            provider=provider,
            tool=tool,
            per_request=per_request,
            source=source,
            checked=checked,
            confirmed=confirmed,
            models=models,
        )

        pricing_tool.additional_properties = d
        return pricing_tool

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
