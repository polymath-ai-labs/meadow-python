from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.provider_team_metric_peak import ProviderTeamMetricPeak
    from ..models.provider_team_metric_sample import ProviderTeamMetricSample


T = TypeVar("T", bound="ProviderTeamMetrics")


@_attrs_define
class ProviderTeamMetrics:
    """
    Attributes:
        team_id (str): Provider team identifier.
        start (datetime.datetime):
        end (datetime.datetime):
        samples (list[ProviderTeamMetricSample]):
        max_concurrent_sandboxes (ProviderTeamMetricPeak | Unset):
        max_sandbox_start_rate (ProviderTeamMetricPeak | Unset):
    """

    team_id: str
    start: datetime.datetime
    end: datetime.datetime
    samples: list[ProviderTeamMetricSample]
    max_concurrent_sandboxes: ProviderTeamMetricPeak | Unset = UNSET
    max_sandbox_start_rate: ProviderTeamMetricPeak | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        team_id = self.team_id

        start = self.start.isoformat()

        end = self.end.isoformat()

        samples = []
        for samples_item_data in self.samples:
            samples_item = samples_item_data.to_dict()
            samples.append(samples_item)

        max_concurrent_sandboxes: dict[str, Any] | Unset = UNSET
        if not isinstance(self.max_concurrent_sandboxes, Unset):
            max_concurrent_sandboxes = self.max_concurrent_sandboxes.to_dict()

        max_sandbox_start_rate: dict[str, Any] | Unset = UNSET
        if not isinstance(self.max_sandbox_start_rate, Unset):
            max_sandbox_start_rate = self.max_sandbox_start_rate.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "team_id": team_id,
                "start": start,
                "end": end,
                "samples": samples,
            }
        )
        if max_concurrent_sandboxes is not UNSET:
            field_dict["max_concurrent_sandboxes"] = max_concurrent_sandboxes
        if max_sandbox_start_rate is not UNSET:
            field_dict["max_sandbox_start_rate"] = max_sandbox_start_rate

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.provider_team_metric_peak import ProviderTeamMetricPeak  # noqa: PLC0415
        from ..models.provider_team_metric_sample import ProviderTeamMetricSample  # noqa: PLC0415

        d = dict(src_dict)
        team_id = d.pop("team_id")

        start = datetime.datetime.fromisoformat(d.pop("start"))

        end = datetime.datetime.fromisoformat(d.pop("end"))

        samples = []
        _samples = d.pop("samples")
        for samples_item_data in _samples:
            samples_item = ProviderTeamMetricSample.from_dict(samples_item_data)

            samples.append(samples_item)

        _max_concurrent_sandboxes = d.pop("max_concurrent_sandboxes", UNSET)
        max_concurrent_sandboxes: ProviderTeamMetricPeak | Unset
        if isinstance(_max_concurrent_sandboxes, Unset):
            max_concurrent_sandboxes = UNSET
        else:
            max_concurrent_sandboxes = ProviderTeamMetricPeak.from_dict(_max_concurrent_sandboxes)

        _max_sandbox_start_rate = d.pop("max_sandbox_start_rate", UNSET)
        max_sandbox_start_rate: ProviderTeamMetricPeak | Unset
        if isinstance(_max_sandbox_start_rate, Unset):
            max_sandbox_start_rate = UNSET
        else:
            max_sandbox_start_rate = ProviderTeamMetricPeak.from_dict(_max_sandbox_start_rate)

        provider_team_metrics = cls(
            team_id=team_id,
            start=start,
            end=end,
            samples=samples,
            max_concurrent_sandboxes=max_concurrent_sandboxes,
            max_sandbox_start_rate=max_sandbox_start_rate,
        )

        provider_team_metrics.additional_properties = d
        return provider_team_metrics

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
