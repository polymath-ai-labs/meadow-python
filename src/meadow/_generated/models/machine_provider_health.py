from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.machine_provider_health_state import MachineProviderHealthState
from ..types import UNSET, Unset

T = TypeVar("T", bound="MachineProviderHealth")


@_attrs_define
class MachineProviderHealth:
    """What Meadow remembers about recent machine creates on this provider with this
    account's key. Present for machine providers (`daytona`, `modal`, `e2b`, `blaxel`, `vercel`, `instabox`, `boat`,
    `primeintellect`, `munito`, `blacksmith`, `hyperbrowser`, `boxesdev`, `sail`, `openrelay`, `agent37`, `kernel`,
    `offstage`, `starsling`, `digitalocean`, `boxd`, `byoc`, `aws`, `gcp`, `runpod`, `lambda`, `beam`) only. It is a
    circuit breaker.
    `closed`: the provider is tried in its usual place. `open`: it failed lately, so a
    create with another provider in its route tries the other one first, until
    `retry_at`. `half_open`: one create is trying it again, and that create's result
    closes it or opens it again. A provider opens after 3 failed creates in a row
    within 10 minutes (timeout or provider error), for 60 seconds, or after one quota,
    capacity or rate limit answer, for 30 seconds. A rejected key (401 or 403) does
    not count. An order the caller or the project set moves an open provider only
    on a hard signal: a quota or capacity answer, or the 3 failures in a row. A
    route with one provider is never reordered. Storing the key again clears it.

        Attributes:
            state (MachineProviderHealthState):
            consecutive_failures (int): Failed creates in the current run of failures.
            last_failure_reason (None | str | Unset): The reason code of the last counted failure, as in
                `attempts[].reason`.
            last_failure_at (datetime.datetime | None | Unset):
            opened_at (datetime.datetime | None | Unset): When the provider last went from `closed` to `open`.
            retry_at (datetime.datetime | None | Unset): While `open`: when the next create may try the provider again.
            last_success_at (datetime.datetime | None | Unset): The last create that ended a run of failures.
    """

    state: MachineProviderHealthState
    consecutive_failures: int
    last_failure_reason: None | str | Unset = UNSET
    last_failure_at: datetime.datetime | None | Unset = UNSET
    opened_at: datetime.datetime | None | Unset = UNSET
    retry_at: datetime.datetime | None | Unset = UNSET
    last_success_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        state = self.state.value

        consecutive_failures = self.consecutive_failures

        last_failure_reason: None | str | Unset
        if isinstance(self.last_failure_reason, Unset):
            last_failure_reason = UNSET
        else:
            last_failure_reason = self.last_failure_reason

        last_failure_at: None | str | Unset
        if isinstance(self.last_failure_at, Unset):
            last_failure_at = UNSET
        elif isinstance(self.last_failure_at, datetime.datetime):
            last_failure_at = self.last_failure_at.isoformat()
        else:
            last_failure_at = self.last_failure_at

        opened_at: None | str | Unset
        if isinstance(self.opened_at, Unset):
            opened_at = UNSET
        elif isinstance(self.opened_at, datetime.datetime):
            opened_at = self.opened_at.isoformat()
        else:
            opened_at = self.opened_at

        retry_at: None | str | Unset
        if isinstance(self.retry_at, Unset):
            retry_at = UNSET
        elif isinstance(self.retry_at, datetime.datetime):
            retry_at = self.retry_at.isoformat()
        else:
            retry_at = self.retry_at

        last_success_at: None | str | Unset
        if isinstance(self.last_success_at, Unset):
            last_success_at = UNSET
        elif isinstance(self.last_success_at, datetime.datetime):
            last_success_at = self.last_success_at.isoformat()
        else:
            last_success_at = self.last_success_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "state": state,
                "consecutive_failures": consecutive_failures,
            }
        )
        if last_failure_reason is not UNSET:
            field_dict["last_failure_reason"] = last_failure_reason
        if last_failure_at is not UNSET:
            field_dict["last_failure_at"] = last_failure_at
        if opened_at is not UNSET:
            field_dict["opened_at"] = opened_at
        if retry_at is not UNSET:
            field_dict["retry_at"] = retry_at
        if last_success_at is not UNSET:
            field_dict["last_success_at"] = last_success_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        state = MachineProviderHealthState(d.pop("state"))

        consecutive_failures = d.pop("consecutive_failures")

        def _parse_last_failure_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        last_failure_reason = _parse_last_failure_reason(d.pop("last_failure_reason", UNSET))

        def _parse_last_failure_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_failure_at_type_0 = datetime.datetime.fromisoformat(data)

                return last_failure_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_failure_at = _parse_last_failure_at(d.pop("last_failure_at", UNSET))

        def _parse_opened_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                opened_at_type_0 = datetime.datetime.fromisoformat(data)

                return opened_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        opened_at = _parse_opened_at(d.pop("opened_at", UNSET))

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

        def _parse_last_success_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_success_at_type_0 = datetime.datetime.fromisoformat(data)

                return last_success_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_success_at = _parse_last_success_at(d.pop("last_success_at", UNSET))

        machine_provider_health = cls(
            state=state,
            consecutive_failures=consecutive_failures,
            last_failure_reason=last_failure_reason,
            last_failure_at=last_failure_at,
            opened_at=opened_at,
            retry_at=retry_at,
            last_success_at=last_success_at,
        )

        machine_provider_health.additional_properties = d
        return machine_provider_health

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
