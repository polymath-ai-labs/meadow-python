from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ProviderTeamMetricSample")


@_attrs_define
class ProviderTeamMetricSample:
    """
    Attributes:
        timestamp (datetime.datetime):
        concurrent_sandboxes (int):
        sandbox_start_rate (float):
    """

    timestamp: datetime.datetime
    concurrent_sandboxes: int
    sandbox_start_rate: float
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        timestamp = self.timestamp.isoformat()

        concurrent_sandboxes = self.concurrent_sandboxes

        sandbox_start_rate = self.sandbox_start_rate

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "timestamp": timestamp,
                "concurrent_sandboxes": concurrent_sandboxes,
                "sandbox_start_rate": sandbox_start_rate,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        timestamp = datetime.datetime.fromisoformat(d.pop("timestamp"))

        concurrent_sandboxes = d.pop("concurrent_sandboxes")

        sandbox_start_rate = d.pop("sandbox_start_rate")

        provider_team_metric_sample = cls(
            timestamp=timestamp,
            concurrent_sandboxes=concurrent_sandboxes,
            sandbox_start_rate=sandbox_start_rate,
        )

        provider_team_metric_sample.additional_properties = d
        return provider_team_metric_sample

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
