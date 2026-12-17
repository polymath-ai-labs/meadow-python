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
    """One try at one provider, for a model call or a machine create.

    Attributes:
        provider (ProviderSlug): The name of a provider. Model providers and machine providers share one list.
            Model providers: `anthropic`, `openai`, `google`, `xai`, `azure`, `bedrock`,
            `vertex`, `openrouter`, `fireworks`, `deepseek`, `wafer`, `modalmodelapis`, `custom`, `fal`, `mistral`,
            `munito`, `luma`, `runanywhere`, `isoquant`, `openlake`, `meshapi`, `arcee`, `truefoundry`, `experientiallabs`,
            `dotwave`, `morse`, `tinfoil`, `replicate`, `morph`, `sail`, `openrelay`. Machine providers: `daytona`, `modal`,
            `e2b`, `blaxel`, `vercel`, `instabox`, `boat`, `primeintellect`, `munito`, `blacksmith`, `hyperbrowser`,
            `boxesdev`, `sail`, `openrelay`, `agent37`, `kernel`, `offstage`, `starsling`, `digitalocean`, `boxd`, `byoc`,
            `aws`, `gcp`, `runpod`, `lambda`, `beam`.
        outcome (AttemptOutcome): How the try ended.

            - `served`: this provider served the request.
            - `unsupported`: the provider cannot do what was asked, such as a resource
              size, a network rule, or a model it does not offer.
            - `refused`: the provider rejected the request or the stored credential.
            - `no_capacity`: the provider had no capacity.
            - `timeout`: the provider did not answer in time.
            - `rate_limited`: the provider answered 429.
            - `error`: any other failure.
        provider_key (str | Unset): The name of the stored key this try used, at the time of the try. Present on
            a model call when the provider has more than one usable key, because each
            key is tried in turn (`GET /v1/provider-keys`). Present on every machine
            create try that reached the provider with a key, because the machine stays
            on that key for its whole life.
        reason (AttemptReason | Unset): A stable code for why the try ended as it did. It is narrower than
            `outcome`, and it is the code to branch on or to count. More values can be
            added: treat one you do not know like `vendor_error`.

            - `served`: this provider served the request.
            - `no_capacity`: the provider had no capacity.
            - `quota_exceeded`: the provider account is out of quota or credit.
            - `rate_limited`: the provider answered 429.
            - `timeout`: the provider did not answer in time.
            - `auth_failed`: the provider rejected the stored provider key.
            - `provider_key_limited`: the provider accepted the stored key and refused
              the call because a spend limit or budget set at the provider is used up,
              such as an OpenRouter key limit or an OpenAI API key spend limit. Raise
              the limit at the provider, or wait for it to reset. The next provider is
              tried.
            - `invalid_request`: the provider rejected the request itself.
            - `refused`: the provider refused for another reason.
            - `unsupported`: the provider cannot do what was asked, such as a model, a
              GPU type, a size or a network rule.
            - `no_provider_key`: skipped, because no usable provider key was stored.
            - `image_pull_failed`, `build_failed`: the provider could not pull or build
              the image (machines).
            - `provider_lost`: the provider lost the machine while it was starting.
            - `max_per_provider`: skipped because the provider already reached `provider.max_per_provider` active machines
            in this project.
            - `conversion_refused`: a model call Meadow refused while converting it to
              this provider's format, with `outcome` `refused`. No provider was called
              for it, and `detail` names the field that could not be converted.
            - `vendor_error`: any other failure.
        spend_code (AttemptSpendCode | Unset): Set on a machine create try that could not buy a machine because the key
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
            a `served` machine attempt it reports resources the provider granted that
            differ from the request, such as `provider granted cpu 2 instead of 1.5` or
            `gpu type H200 instead of H100`. It says
            `provider built a copy of the image for this size` when this create made a
            new Daytona snapshot for an `image_id`. On the `served` attempt of a
            machine that became `failed` with `provider_lost`, it also says why the
            provider ended the machine when the provider reports a reason, such as
            `e2b ended the machine by an e2b administrative action`. On an `unsupported` attempt it
            carries the provider's size limit, such as
            `daytona cannot serve this size: CPU request 8 exceeds maximum allowed per machine (4)`.
            Absent when there is nothing to say.
        duration_ms (int | Unset): How long the try took, in milliseconds.
        attempt (int | Unset): The place of this try in the request: 1, 2 and so on, in the order they happened.
        provider_key_id (str | Unset): On a model call: the id of the stored provider key this try used. Absent when the
            try had none.
        provider_key_name (str | Unset): On a model call: the name of the stored provider key this try used, whatever
            the number of keys in the route. Absent when the try had none.
        model (str | Unset): On a model call: the model id Meadow sent to the provider.
        http_status (int | Unset): The HTTP status the provider answered this try with. Absent when it did not answer or
            the try was not sent.
        provider_request_id (str | Unset): On a model call: the provider's own id for this try, from its response
            headers. Absent when the provider sent none or did not answer.
        may_have_billed (bool | Unset): On a model call: true when the provider may have billed this try although its
            answer was not used. Absent otherwise.
        provider_status (int | Unset): On a machine create try: the HTTP status the machine provider answered with,
            such as `409`. Absent when the provider did not answer with an HTTP error.
        provider_code (str | Unset): On a machine create try: the provider's own error code, such as Boat's
            `fork_failed`, or a fixed code Meadow gives a provider answer that has none,
            such as `queue_timeout_not_enabled`. It is never the provider's message. Absent
            when the provider sent no code Meadow can show, which includes a code that is
            not 1 to 64 lowercase letters, digits, `_`, `.` or `-`, and any answer to a call
            that carried registry credentials.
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
    attempt: int | Unset = UNSET
    provider_key_id: str | Unset = UNSET
    provider_key_name: str | Unset = UNSET
    model: str | Unset = UNSET
    http_status: int | Unset = UNSET
    provider_request_id: str | Unset = UNSET
    may_have_billed: bool | Unset = UNSET
    provider_status: int | Unset = UNSET
    provider_code: str | Unset = UNSET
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

        attempt = self.attempt

        provider_key_id = self.provider_key_id

        provider_key_name = self.provider_key_name

        model = self.model

        http_status = self.http_status

        provider_request_id = self.provider_request_id

        may_have_billed = self.may_have_billed

        provider_status = self.provider_status

        provider_code = self.provider_code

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
        if attempt is not UNSET:
            field_dict["attempt"] = attempt
        if provider_key_id is not UNSET:
            field_dict["provider_key_id"] = provider_key_id
        if provider_key_name is not UNSET:
            field_dict["provider_key_name"] = provider_key_name
        if model is not UNSET:
            field_dict["model"] = model
        if http_status is not UNSET:
            field_dict["http_status"] = http_status
        if provider_request_id is not UNSET:
            field_dict["provider_request_id"] = provider_request_id
        if may_have_billed is not UNSET:
            field_dict["may_have_billed"] = may_have_billed
        if provider_status is not UNSET:
            field_dict["provider_status"] = provider_status
        if provider_code is not UNSET:
            field_dict["provider_code"] = provider_code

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

        attempt = d.pop("attempt", UNSET)

        provider_key_id = d.pop("provider_key_id", UNSET)

        provider_key_name = d.pop("provider_key_name", UNSET)

        model = d.pop("model", UNSET)

        http_status = d.pop("http_status", UNSET)

        provider_request_id = d.pop("provider_request_id", UNSET)

        may_have_billed = d.pop("may_have_billed", UNSET)

        provider_status = d.pop("provider_status", UNSET)

        provider_code = d.pop("provider_code", UNSET)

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
            attempt=attempt,
            provider_key_id=provider_key_id,
            provider_key_name=provider_key_name,
            model=model,
            http_status=http_status,
            provider_request_id=provider_request_id,
            may_have_billed=may_have_billed,
            provider_status=provider_status,
            provider_code=provider_code,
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
