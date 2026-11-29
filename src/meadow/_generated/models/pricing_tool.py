from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="PricingTool")


@_attrs_define
class PricingTool:
    """The price of one request to a vendor's server tool, in US dollars.

    Attributes:
        provider (str):  Example: anthropic.
        tool (str):  Example: web_search.
        per_request (str):  Example: 0.01.
        source (str):
        checked (datetime.date):
        confirmed (bool):
    """

    provider: str
    tool: str
    per_request: str
    source: str
    checked: datetime.date
    confirmed: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        provider = self.provider

        tool = self.tool

        per_request = self.per_request

        source = self.source

        checked = self.checked.isoformat()

        confirmed = self.confirmed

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

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        provider = d.pop("provider")

        tool = d.pop("tool")

        per_request = d.pop("per_request")

        source = d.pop("source")

        checked = datetime.date.fromisoformat(d.pop("checked"))

        confirmed = d.pop("confirmed")

        pricing_tool = cls(
            provider=provider,
            tool=tool,
            per_request=per_request,
            source=source,
            checked=checked,
            confirmed=confirmed,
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
