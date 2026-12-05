from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.skipped_provider_provider import SkippedProviderProvider
from ..types import UNSET, Unset

T = TypeVar("T", bound="SkippedProvider")


@_attrs_define
class SkippedProvider:
    """One provider that Meadow moved to the end of a sandbox create's route, and why.

    Attributes:
        provider (SkippedProviderProvider):
        reason (str): The attempt reason that opened the provider's breaker, as in
            `attempts[].reason`: `quota_exceeded`, `no_capacity`, `rate_limited`,
            `timeout` or `vendor_error`. More values can be added.

            A route you set with `provider.order` or the project's
            `routing.sandboxes.order` is tried as written unless the first provider is
            open on a hard signal: the provider answered `quota_exceeded` or
            `no_capacity` for this account, or 3 creates in a row failed with
            `timeout` or `vendor_error` within 10 minutes. A route with no order
            (Meadow's default, or `provider.only` alone) moves any open provider back,
            `rate_limited` included.
        health_state (str): The breaker state when the provider was moved, as in `sandbox_health.state`: `open` or
            `half_open`.
        consecutive_failures (int): Failed creates in the run that opened the breaker.
        skipped_at (datetime.datetime): When Meadow moved the provider.
        retry_at (datetime.datetime | None | Unset): When the breaker lets a create try the provider again.
    """

    provider: SkippedProviderProvider
    reason: str
    health_state: str
    consecutive_failures: int
    skipped_at: datetime.datetime
    retry_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        provider = self.provider.value

        reason = self.reason

        health_state = self.health_state

        consecutive_failures = self.consecutive_failures

        skipped_at = self.skipped_at.isoformat()

        retry_at: None | str | Unset
        if isinstance(self.retry_at, Unset):
            retry_at = UNSET
        elif isinstance(self.retry_at, datetime.datetime):
            retry_at = self.retry_at.isoformat()
        else:
            retry_at = self.retry_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "provider": provider,
                "reason": reason,
                "health_state": health_state,
                "consecutive_failures": consecutive_failures,
                "skipped_at": skipped_at,
            }
        )
        if retry_at is not UNSET:
            field_dict["retry_at"] = retry_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        provider = SkippedProviderProvider(d.pop("provider"))

        reason = d.pop("reason")

        health_state = d.pop("health_state")

        consecutive_failures = d.pop("consecutive_failures")

        skipped_at = datetime.datetime.fromisoformat(d.pop("skipped_at"))

        def _parse_retry_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                retry_at_type_0 = datetime.datetime.fromisoformat(data)

                return retry_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        retry_at = _parse_retry_at(d.pop("retry_at", UNSET))

        skipped_provider = cls(
            provider=provider,
            reason=reason,
            health_state=health_state,
            consecutive_failures=consecutive_failures,
            skipped_at=skipped_at,
            retry_at=retry_at,
        )

        skipped_provider.additional_properties = d
        return skipped_provider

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
