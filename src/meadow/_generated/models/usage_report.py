from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.usage_report_bucket import UsageReportBucket
from ..models.usage_report_group_by import UsageReportGroupBy
from ..models.usage_report_object import UsageReportObject

if TYPE_CHECKING:
    from ..models.usage_key_totals import UsageKeyTotals
    from ..models.usage_model_stats import UsageModelStats
    from ..models.usage_point import UsagePoint
    from ..models.usage_sandboxes import UsageSandboxes
    from ..models.usage_totals import UsageTotals


T = TypeVar("T", bound="UsageReport")


@_attrs_define
class UsageReport:
    """Usage and cost over a date range. See `GET /v1/usage`.

    Attributes:
        object_ (UsageReportObject): Always `usage`.
        from_ (datetime.datetime): Start of the range that was read. Example: 2026-01-01T00:01:00Z.
        to (datetime.datetime): End of the range, excluded. Example: 2026-01-01T00:34:00Z.
        bucket (UsageReportBucket):  Example: day.
        group_by (UsageReportGroupBy):  Example: model.
        currency (str): The currency of every cost field. Always `USD`. Example: USD.
        price_version (str): The version of Meadow's price table that is in use now. Each record keeps the version it
            was priced with. Example: 2026-11-25.1.
        totals (UsageTotals): Counts and cost for one group of records. Token sums count measured calls only. Cost
            fields are US dollars and leave out every record whose cost is unknown.
        series (list[UsagePoint]): One point per bucket and group that has any usage, in time order. A bucket with no
            usage has no point.
        by_model (list[UsageModelStats]): Per-model figures for the range, highest cost first. At most 200.
        by_key (list[UsageKeyTotals]): Per-key totals for the range, highest cost first. At most 50.
        sandboxes (UsageSandboxes): Sandbox figures for the range.
    """

    object_: UsageReportObject
    from_: datetime.datetime
    to: datetime.datetime
    bucket: UsageReportBucket
    group_by: UsageReportGroupBy
    currency: str
    price_version: str
    totals: UsageTotals
    series: list[UsagePoint]
    by_model: list[UsageModelStats]
    by_key: list[UsageKeyTotals]
    sandboxes: UsageSandboxes
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        from_ = self.from_.isoformat()

        to = self.to.isoformat()

        bucket = self.bucket.value

        group_by = self.group_by.value

        currency = self.currency

        price_version = self.price_version

        totals = self.totals.to_dict()

        series = []
        for series_item_data in self.series:
            series_item = series_item_data.to_dict()
            series.append(series_item)

        by_model = []
        for by_model_item_data in self.by_model:
            by_model_item = by_model_item_data.to_dict()
            by_model.append(by_model_item)

        by_key = []
        for by_key_item_data in self.by_key:
            by_key_item = by_key_item_data.to_dict()
            by_key.append(by_key_item)

        sandboxes = self.sandboxes.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "from": from_,
                "to": to,
                "bucket": bucket,
                "group_by": group_by,
                "currency": currency,
                "price_version": price_version,
                "totals": totals,
                "series": series,
                "by_model": by_model,
                "by_key": by_key,
                "sandboxes": sandboxes,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.usage_key_totals import UsageKeyTotals  # noqa: PLC0415
        from ..models.usage_model_stats import UsageModelStats  # noqa: PLC0415
        from ..models.usage_point import UsagePoint  # noqa: PLC0415
        from ..models.usage_sandboxes import UsageSandboxes  # noqa: PLC0415
        from ..models.usage_totals import UsageTotals  # noqa: PLC0415

        d = dict(src_dict)
        object_ = UsageReportObject(d.pop("object"))

        from_ = datetime.datetime.fromisoformat(d.pop("from"))

        to = datetime.datetime.fromisoformat(d.pop("to"))

        bucket = UsageReportBucket(d.pop("bucket"))

        group_by = UsageReportGroupBy(d.pop("group_by"))

        currency = d.pop("currency")

        price_version = d.pop("price_version")

        totals = UsageTotals.from_dict(d.pop("totals"))

        series = []
        _series = d.pop("series")
        for series_item_data in _series:
            series_item = UsagePoint.from_dict(series_item_data)

            series.append(series_item)

        by_model = []
        _by_model = d.pop("by_model")
        for by_model_item_data in _by_model:
            by_model_item = UsageModelStats.from_dict(by_model_item_data)

            by_model.append(by_model_item)

        by_key = []
        _by_key = d.pop("by_key")
        for by_key_item_data in _by_key:
            by_key_item = UsageKeyTotals.from_dict(by_key_item_data)

            by_key.append(by_key_item)

        sandboxes = UsageSandboxes.from_dict(d.pop("sandboxes"))

        usage_report = cls(
            object_=object_,
            from_=from_,
            to=to,
            bucket=bucket,
            group_by=group_by,
            currency=currency,
            price_version=price_version,
            totals=totals,
            series=series,
            by_model=by_model,
            by_key=by_key,
            sandboxes=sandboxes,
        )

        usage_report.additional_properties = d
        return usage_report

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
