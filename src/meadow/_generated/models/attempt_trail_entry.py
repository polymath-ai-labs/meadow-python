from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.attempt_trail_entry_outcome import AttemptTrailEntryOutcome

T = TypeVar("T", bound="AttemptTrailEntry")


@_attrs_define
class AttemptTrailEntry:
    """One try of a model call, as the call's record keeps it. It holds ids, codes,
    statuses and durations only: no prompt, no answer, no provider error text and no
    credential. Under zero data retention it holds the same fields, since none of
    them is content. A record keeps at most 16 tries: a call that made more keeps the
    first 15 and the last, and `attempts` on the record still counts every try.

        Attributes:
            attempt (int): The place of this try in the call: 1, 2 and so on, in the order they happened. Example: 1.
            provider (str): The provider tried. Example: openrouter.
            provider_key_id (None | str): The id of the stored provider key this try used. `null` when the try had none.
                Example: pk_000000000000000000000041.
            provider_key_name (None | str): The name of that key at the time of the try. `null` when the try had none.
                Example: default.
            model (str): The model id Meadow sent to the provider. Example: anthropic/claude-haiku-4.5.
            outcome (AttemptTrailEntryOutcome): How the try ended.

                - `served`: this try answered the call.
                - `refused`: the provider answered with an error status, such as 401, 404, 429 or
                  a 5xx, and did not bill; or Meadow skipped the try before sending it, because
                  the model cannot take the request or the key was gone.
                - `failed`: no answer (a connection error or a timeout), or an answer Meadow
                  could not use that costs nothing.
                - `abandoned`: the provider may have billed this try although its answer was
                  not used. The call also has an `abandoned_attempt` record for it.
                 Example: refused.
            reason (str): The stable reason code of the try, the same values as `reason` on an error's `attempts[]`:
                `served`, `auth_failed`, `rate_limited`, `quota_exceeded`, `timeout`, `vendor_error` and so on. Example:
                auth_failed.
            http_status (int | None): The HTTP status the provider answered with. `null` when it did not answer or the try
                was not sent. Example: 400.
            duration_ms (int): How long the try took, in milliseconds. Example: 200.
            provider_request_id (None | str): The provider's own id for this try, from its response headers, to find it in
                the provider's logs. `null` when the provider sent none or did not answer. Example:
                gen-0000000000-00000000000000000000.
    """

    attempt: int
    provider: str
    provider_key_id: None | str
    provider_key_name: None | str
    model: str
    outcome: AttemptTrailEntryOutcome
    reason: str
    http_status: int | None
    duration_ms: int
    provider_request_id: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        attempt = self.attempt

        provider = self.provider

        provider_key_id: None | str
        provider_key_id = self.provider_key_id

        provider_key_name: None | str
        provider_key_name = self.provider_key_name

        model = self.model

        outcome = self.outcome.value

        reason = self.reason

        http_status: int | None
        http_status = self.http_status

        duration_ms = self.duration_ms

        provider_request_id: None | str
        provider_request_id = self.provider_request_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "attempt": attempt,
                "provider": provider,
                "provider_key_id": provider_key_id,
                "provider_key_name": provider_key_name,
                "model": model,
                "outcome": outcome,
                "reason": reason,
                "http_status": http_status,
                "duration_ms": duration_ms,
                "provider_request_id": provider_request_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        attempt = d.pop("attempt")

        provider = d.pop("provider")

        def _parse_provider_key_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        provider_key_id = _parse_provider_key_id(d.pop("provider_key_id"))

        def _parse_provider_key_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        provider_key_name = _parse_provider_key_name(d.pop("provider_key_name"))

        model = d.pop("model")

        outcome = AttemptTrailEntryOutcome(d.pop("outcome"))

        reason = d.pop("reason")

        def _parse_http_status(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        http_status = _parse_http_status(d.pop("http_status"))

        duration_ms = d.pop("duration_ms")

        def _parse_provider_request_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        provider_request_id = _parse_provider_request_id(d.pop("provider_request_id"))

        attempt_trail_entry = cls(
            attempt=attempt,
            provider=provider,
            provider_key_id=provider_key_id,
            provider_key_name=provider_key_name,
            model=model,
            outcome=outcome,
            reason=reason,
            http_status=http_status,
            duration_ms=duration_ms,
            provider_request_id=provider_request_id,
        )

        attempt_trail_entry.additional_properties = d
        return attempt_trail_entry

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
