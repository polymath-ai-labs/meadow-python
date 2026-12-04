from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.attempt_outcome import AttemptOutcome
from ..models.attempt_reason import AttemptReason
from ..models.attempt_spend_code import AttemptSpendCode
from ..models.provider_slug import ProviderSlug
from ..types import UNSET, Unset

T = TypeVar("T", bound="Attempt")


@_attrs_define
class Attempt:
    """One try at one vendor, for a model call or a sandbox create.

    Attributes:
        provider (ProviderSlug): The name of a vendor. Model providers and sandbox providers share one list.
            Model providers: `anthropic`, `openai`, `google`, `xai`, `azure`, `bedrock`,
            `vertex`, `openrouter`, `fireworks`, `deepseek`. Sandbox providers: `daytona`, `modal`, `e2b`, `blaxel`,
            `vercel`, `instabox`, `boat`, `primeintellect`.
        outcome (AttemptOutcome): How the try ended.

            - `served`: this vendor served the request.
            - `unsupported`: the vendor cannot do what was asked, such as a resource
              size, a network rule, or a model it does not offer.
            - `refused`: the vendor rejected the request or the stored credential.
            - `no_capacity`: the vendor had no capacity.
            - `timeout`: the vendor did not answer in time.
            - `rate_limited`: the vendor answered 429.
            - `error`: any other failure.
        provider_key (str | Unset): The name of the stored key this try used, at the time of the try. Present on
            a model call when the provider has more than one usable key, because each
            key is tried in turn (`GET /v1/provider-keys`). Present on every sandbox
            create try that reached the provider with a key, because the sandbox stays
            on that key for its whole life.
        reason (AttemptReason | Unset): A stable code for why the try ended as it did. It is narrower than
            `outcome`, and it is the code to branch on or to count. More values can be
            added: treat one you do not know like `vendor_error`.

            - `served`: this vendor served the request.
            - `no_capacity`: the vendor had no capacity.
            - `quota_exceeded`: the vendor account is out of quota or credit.
            - `rate_limited`: the vendor answered 429.
            - `timeout`: the vendor did not answer in time.
            - `auth_failed`: the vendor rejected the stored vendor key.
            - `invalid_request`: the vendor rejected the request itself.
            - `refused`: the vendor refused for another reason.
            - `unsupported`: the vendor cannot do what was asked, such as a model, a
              GPU type, a size or a network rule.
            - `no_provider_key`: skipped, because no usable vendor key was stored.
            - `image_pull_failed`, `build_failed`: the vendor could not pull or build
              the image (sandboxes).
            - `provider_lost`: the vendor lost the sandbox while it was starting.
            - `vendor_error`: any other failure.
        spend_code (AttemptSpendCode | Unset): Set on a sandbox create try that could not buy a machine because the key
            or
            a hard budget has no room for it: the 402 code the create's hold was refused
            with. It happens on a macOS create the project accepted to run only on a Mac
            it already paid for, when that Mac had no free slot (`outcome` `no_capacity`).
            Retrying does not help until the key's limit or the budget has room.
        started_at (datetime.datetime | Unset): When Meadow started this try. Absent on attempts recorded before
            2026-11-24.
        finished_at (datetime.datetime | Unset): When this try ended.
        detail (str | Unset): A short description of what happened, written by Meadow, such as
            `provider returned HTTP 404`. On
            a `served` sandbox attempt it reports resources the vendor granted that
            differ from the request, such as `provider granted cpu 2 instead of 1.5` or
            `gpu type H200 instead of H100`. It says
            `provider built a copy of the image for this size` when this create made a
            new Daytona snapshot for an `image_id`. On the `served` attempt of a
            sandbox that became `failed` with `provider_lost`, it also says why the
            provider ended the sandbox when the provider reports a reason, such as
            `e2b ended the sandbox by an e2b administrative action`. On an `unsupported` attempt it
            carries the vendor's size limit, such as
            `daytona cannot serve this size: CPU request 8 exceeds maximum allowed per sandbox (4)`.
            Absent when there is nothing to say.
        duration_ms (int | Unset): How long the try took, in milliseconds.
    """

    provider: ProviderSlug
    outcome: AttemptOutcome
    provider_key: str | Unset = UNSET
    reason: AttemptReason | Unset = UNSET
    spend_code: AttemptSpendCode | Unset = UNSET
    started_at: datetime.datetime | Unset = UNSET
    finished_at: datetime.datetime | Unset = UNSET
    detail: str | Unset = UNSET
    duration_ms: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        provider = self.provider.value

        outcome = self.outcome.value

        provider_key = self.provider_key

        reason: str | Unset = UNSET
        if not isinstance(self.reason, Unset):
            reason = self.reason.value

        spend_code: str | Unset = UNSET
        if not isinstance(self.spend_code, Unset):
            spend_code = self.spend_code.value

        started_at: str | Unset = UNSET
        if not isinstance(self.started_at, Unset):
            started_at = self.started_at.isoformat()

        finished_at: str | Unset = UNSET
        if not isinstance(self.finished_at, Unset):
            finished_at = self.finished_at.isoformat()

        detail = self.detail

        duration_ms = self.duration_ms

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "provider": provider,
                "outcome": outcome,
            }
        )
        if provider_key is not UNSET:
            field_dict["provider_key"] = provider_key
        if reason is not UNSET:
            field_dict["reason"] = reason
        if spend_code is not UNSET:
            field_dict["spend_code"] = spend_code
        if started_at is not UNSET:
            field_dict["started_at"] = started_at
        if finished_at is not UNSET:
            field_dict["finished_at"] = finished_at
        if detail is not UNSET:
            field_dict["detail"] = detail
        if duration_ms is not UNSET:
            field_dict["duration_ms"] = duration_ms

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        provider = ProviderSlug(d.pop("provider"))

        outcome = AttemptOutcome(d.pop("outcome"))

        provider_key = d.pop("provider_key", UNSET)

        _reason = d.pop("reason", UNSET)
        reason: AttemptReason | Unset
        if isinstance(_reason, Unset):
            reason = UNSET
        else:
            reason = AttemptReason(_reason)

        _spend_code = d.pop("spend_code", UNSET)
        spend_code: AttemptSpendCode | Unset
        if isinstance(_spend_code, Unset):
            spend_code = UNSET
        else:
            spend_code = AttemptSpendCode(_spend_code)

        _started_at = d.pop("started_at", UNSET)
        started_at: datetime.datetime | Unset
        if isinstance(_started_at, Unset):
            started_at = UNSET
        else:
            started_at = datetime.datetime.fromisoformat(_started_at)

        _finished_at = d.pop("finished_at", UNSET)
        finished_at: datetime.datetime | Unset
        if isinstance(_finished_at, Unset):
            finished_at = UNSET
        else:
            finished_at = datetime.datetime.fromisoformat(_finished_at)

        detail = d.pop("detail", UNSET)

        duration_ms = d.pop("duration_ms", UNSET)

        attempt = cls(
            provider=provider,
            outcome=outcome,
            provider_key=provider_key,
            reason=reason,
            spend_code=spend_code,
            started_at=started_at,
            finished_at=finished_at,
            detail=detail,
            duration_ms=duration_ms,
        )

        attempt.additional_properties = d
        return attempt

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
