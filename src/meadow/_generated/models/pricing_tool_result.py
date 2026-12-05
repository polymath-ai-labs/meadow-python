from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="PricingToolResult")


@_attrs_define
class PricingToolResult:
    """The largest result Meadow has measured for one use of one server tool.

    Attributes:
        api (str): The request format family that lists the tool: `anthropic`, `openai`, `xai` or `google`. Example:
            anthropic.
        tool (str): The tool, such as `web_search`, `web_fetch`, `code_execution` or `google_search`. Example:
            web_search.
        largest_result_tokens (int): The most input tokens one use of the tool was measured to add. Example: 10000.
        source (str): Where the measurement was made.
        checked (datetime.date):  Example: 2026-12-04.
    """

    api: str
    tool: str
    largest_result_tokens: int
    source: str
    checked: datetime.date
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        api = self.api

        tool = self.tool

        largest_result_tokens = self.largest_result_tokens

        source = self.source

        checked = self.checked.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "api": api,
                "tool": tool,
                "largest_result_tokens": largest_result_tokens,
                "source": source,
                "checked": checked,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        api = d.pop("api")

        tool = d.pop("tool")

        largest_result_tokens = d.pop("largest_result_tokens")

        source = d.pop("source")

        checked = datetime.date.fromisoformat(d.pop("checked"))

        pricing_tool_result = cls(
            api=api,
            tool=tool,
            largest_result_tokens=largest_result_tokens,
            source=source,
            checked=checked,
        )

        pricing_tool_result.additional_properties = d
        return pricing_tool_result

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
