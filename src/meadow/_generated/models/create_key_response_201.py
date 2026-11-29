from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.key_create_allowed_providers_item import KeyCreateAllowedProvidersItem
from ..models.key_create_allowed_sandbox_providers_item import KeyCreateAllowedSandboxProvidersItem
from ..models.key_create_limit_action_type_1 import KeyCreateLimitActionType1
from ..models.key_create_limit_action_type_2_type_1 import KeyCreateLimitActionType2Type1
from ..models.key_create_limit_action_type_3_type_1 import KeyCreateLimitActionType3Type1
from ..models.key_create_limit_reset_type_1 import KeyCreateLimitResetType1
from ..models.key_create_limit_reset_type_2_type_1 import KeyCreateLimitResetType2Type1
from ..models.key_create_limit_reset_type_3_type_1 import KeyCreateLimitResetType3Type1
from ..models.key_create_scopes_item import KeyCreateScopesItem
from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateKeyResponse201")


@_attrs_define
class CreateKeyResponse201:
    """
    Attributes:
        project_id (str): The project the key belongs to. It can be any project of the account.
        id (str): The key id (`key_...`). Use it to read, update or revoke the key. It is not the secret.
        created_at (datetime.datetime): When the key was minted.
        name (str | Unset): A label for people. Absent from responses when not given.
        scopes (list[KeyCreateScopesItem] | Unset): What the key may do. `models` covers model calls. `sandboxes` covers
            sandboxes, images, and build contexts. `admin` covers projects, keys, and
            provider keys. When left out, the new key gets the minting key's scopes among
            `models` and `sandboxes`. It gets `admin` only when this names it. Must not
            be empty.
        allowed_models (list[str] | Unset): Model ids the key may call. Left out, the key may call any model. An empty
            list returns 400: leave the field out instead. Absent from responses when
            not set.

            Matching is exact and case-sensitive, after Meadow reads the id the way a
            request's `model` is read. A plain id such as `claude-haiku-5-5` allows that
            model on every provider that serves it. A vendor alias counts as the model it
            names (`claude-haiku-4-5` and `claude-haiku-4-5-20251001` are one model), and
            a leading `meadow/` is dropped. A prefixed id such as
            `anthropic/claude-haiku-5-5` allows the model on that provider only. A
            prefix Meadow does not know returns 400.

            The list is checked against the model the request names, before any vendor
            is called. When the vendor answers with another snapshot or reroutes the
            model, the call is served and the usage record's `served_model` shows what
            answered.

            A key minted by a key with `allowed_models` must name models from that list.
            A key is also held by the `allowed_models` of every key above it, at the
            moment of each call.
        allowed_providers (list[KeyCreateAllowedProvidersItem] | Unset): The model providers the key's calls may be
            routed to. Left out, any. An
            empty list returns 400. Absent from responses when not set. OpenRouter
            guardrails use the same name.

            It applies to every attempt of a call: the default route, `provider.order`,
            `provider.only`, a prefixed model id, the fallback models in `models` and
            each fallback to the next provider. A call whose route keeps no provider on
            the list returns 403 `key_provider_access_denied` before any vendor is
            called. `GET /v1/models` lists only these providers. The name is the
            Meadow provider whose stored key pays for the call: with `openrouter` on the
            list, OpenRouter still picks its own upstream.

            A key minted by a key with `allowed_providers` must name providers from the
            minting key's list. A key is also held by the `allowed_providers` of every
            key above it, at the moment of each call.
        allowed_sandbox_providers (list[KeyCreateAllowedSandboxProvidersItem] | Unset): The sandbox providers the key
            may create sandboxes and build images on.
            Left out, any. An empty list returns 400. Absent from responses when not
            set. It applies to the create, its failover to the next provider, and
            `build_on`. A create whose route keeps no provider on the list returns 403
            `key_provider_access_denied`. A sandbox already running stays reachable
            after its provider leaves the list.

            A key minted by a key with `allowed_sandbox_providers` must name providers
            from the minting key's list. A key is also held by the list of every key
            above it. A key made for a sandbox with `model_access` or `sandbox_access`
            gets the creating key's three lists.
        expires_at (datetime.datetime | None | Unset): When the key stops working. Must be in the future. Null or left
            out means it does not expire.
        max_requests (int | None | Unset): The most model requests the key may make in one period: its whole life, or
            each day, week or month when `limit_reset` is set. Null or left out means no limit.
        max_tokens (int | None | Unset): The most model tokens, input plus output, the key may use in one period. Null
            or left out means no limit. A key with this limit must send an output cap on every model request. The check uses
            an estimate, so one call can pass the limit before later calls are refused.
        limit (float | None | Unset): The most US dollars the key may spend in one period: its whole life, or
            each day, week or month when `limit_reset` is set. The name and the unit
            are OpenRouter's `limit`. Null or left out means no dollar limit.

            Send a plain JSON number, at least 0 and below 10^12, with at most 12
            decimal places. Meadow reads the digits as written and never through a
            binary float, so `0.1` is one tenth exactly. A value with more decimal
            places returns 400.

            It counts model spend only, at list price, of this key and of every key
            minted from it. Sandbox dollars never count toward it. Once it is spent, new
            model calls and new sandbox creates are refused. Before a model call Meadow reserves the most the call can
            cost (its estimated tokens at the model's highest price) and refuses the
            call with 402 `key_spend_limit_exceeded` when that does not fit. After the
            call it charges what the call cost. One call can end above the limit, and
            every later call is refused until the limit resets or is raised.

            A key with this limit, or under a key with one, must send an output cap on
            every model request. It can only call models Meadow holds a price for at
            the provider that serves them: a route that includes any other provider
            returns 403 `key_spend_price_unknown`. See the Spend limits guide.

            A minted key does not need a `limit` of its own. It spends from what the
            keys above it have left. When it has one, it cannot be higher than the
            minting key's.
        limit_action (KeyCreateLimitActionType1 | KeyCreateLimitActionType2Type1 | KeyCreateLimitActionType3Type1 | None
            | Unset): What happens to running sandboxes when this key's `limit` is spent. The
            `limit` counts model spend only, so only model calls can spend it. Null
            or left out, the default, leaves them running: only new sandboxes and
            model calls are refused. `stop_sandboxes` also deletes every running
            sandbox made with this key or with a key minted from it, within about a
            minute of model calls spending the limit. It is the same delete as
            `DELETE /v1/sandboxes/{sandbox_id}`: the sandbox ends as `terminated`, its
            `sandbox.terminated` webhook event is sent, and work in it is lost.

            It acts only on the `limit` of the key it is set on. No reference product
            stops running compute at a budget, so the name is Meadow's, in the
            `limit_` family.
        max_sandboxes (int | None | Unset): The most sandboxes that may be alive at once among those made by this key
            and by every key minted from it. Null or left out means no cap. A sandbox
            counts while it is `creating`, `running` or `terminating`, and while it is
            `failed` with a vendor sandbox Meadow has not yet confirmed deleted. The
            count and the create are one database transaction, so two creates sent
            together cannot both take the last place. A create past the cap returns
            403 `key_sandbox_limit_exceeded`. It counts sandboxes, not dollars.
        limit_reset (KeyCreateLimitResetType1 | KeyCreateLimitResetType2Type1 | KeyCreateLimitResetType3Type1 | None |
            Unset): When the key's `max_requests`, `max_tokens` and `limit` counters go back to zero. The
            name, the values and the clock are OpenRouter's `limit_reset`: `daily` resets
            at midnight UTC, `weekly` on Monday at midnight UTC (weeks run Monday to
            Sunday), `monthly` on the first of the month at midnight UTC. Null or left
            out means no reset: the limits cover the key's whole life. One value covers
            every limit of the key.

            A minted key does not inherit `limit_reset`. It gets the value sent when it
            is minted, or none. Its `max_requests` and `max_tokens` still cannot be
            larger numbers than the minting key's, whatever the two reset periods are.
            Its usage counts against the minting key and every key above it, each in
            that key's own period, so a child's reset never lifts a limit above it.

            A call reserved before a boundary and finished after it is charged to the
            new period.
        last4 (str | Unset): The last four characters of the secret.
        disabled (bool | Unset): True when the key was switched off with `PATCH /v1/keys/{key_id}`. A
            disabled key and the keys minted from it are refused with 401.
        requests_used (int | Unset): Model requests counted against this key in its current period (its whole
            life when `limit_reset` is null). It includes the requests of every key
            minted from this one, at any depth.

            A key with a `max_requests` or `max_tokens`, on itself or on a key above
            it, is counted as each call is admitted. A key with no limit anywhere in
            its chain is counted from the usage records instead (`GET /v1/usage`):
            calls that were served. Today and yesterday (UTC) are read from the
            single records, a few seconds behind. Earlier days are read from the
            daily totals Meadow keeps.
        tokens_used (int | Unset): Tokens charged to this key in its current period, counted like
            `requests_used`. For a key with no limit in its chain it is the input
            plus output tokens of the usage records, estimates included.
        usage (float | None | Unset): US dollars charged to this key in its current period, the keys minted
            from it included. The name is OpenRouter's `usage`. Null when neither
            this key nor a key above it has a `limit`: Meadow counts dollars against
            a key only while a `limit` applies to it, and `GET /v1/usage` has the
            spend of any key.

            It is the number the limit is checked against. A call whose cost could
            not be computed is charged its reserved estimate here and has no cost in
            `GET /v1/usage`, so this can be higher than the sum of the usage records.
        limit_remaining (float | None | Unset): What the key can still spend: the least of `limit` minus `usage` over
            this key and every key above it, never below 0. The name is OpenRouter's
            `limit_remaining`. Null when none of them has a `limit`. Dollars held by
            calls in flight are not subtracted, so a call can be refused while this
            is above 0.
        requests_remaining (int | None | Unset): `max_requests` minus `requests_used`, never below 0. Null when the key
            has
            no `max_requests`. It does not look at the keys above this one, whose own
            limits can stop a call first.
        tokens_remaining (int | None | Unset): `max_tokens` minus `tokens_used`, never below 0. Null when the key has no
            `max_tokens`. Tokens held by calls in flight are not subtracted, so a call
            can be refused while this is above 0.
        last_used_at (datetime.datetime | None | Unset): When this key last authenticated a call of any kind (a model
            call, a
            sandbox call, a key or project call), or when a model call was last
            counted against it or a key below it, whichever is later. It is written
            at most once a minute for each key, so it can be up to a minute behind.
            The write runs beside the call and lands up to 2 seconds after it.
            Null for a key that was never used. Reading a key with itself
            (`GET /v1/key`) is a use of that key, and that same call can still
            show the earlier value.
        limit_reset_at (datetime.datetime | None | Unset): The next time the counters reset, in UTC. Null when
            `limit_reset` is null.
            OpenRouter returns no such field. It is here so that you need not compute
            the boundary.
        parent_key_id (None | str | Unset): The key that minted this one. Null for a key no other key minted, such as
            the first admin key. Follow it upward to see the tree: revoking a key
            revokes every key below it.
        revoked_at (datetime.datetime | None | Unset): When the key was revoked. Null while it is live.
        previous_secret_expires_at (datetime.datetime | None | Unset): When the secret replaced by `POST
            /v1/keys/{key_id}/rotate` stops working. Null when the key has one secret: it was never rotated, it was rotated
            with no grace period, or the grace period is over.
        created_by_user_id (None | str | Unset): The signed-in person who minted this key in the dashboard. Null for a
            key
            another key minted. A person with the `member` role sees only the keys
            they minted.
        secret (str | Unset): The key itself, starting with `mdw_`. Shown once.
    """

    project_id: str
    id: str
    created_at: datetime.datetime
    name: str | Unset = UNSET
    scopes: list[KeyCreateScopesItem] | Unset = UNSET
    allowed_models: list[str] | Unset = UNSET
    allowed_providers: list[KeyCreateAllowedProvidersItem] | Unset = UNSET
    allowed_sandbox_providers: list[KeyCreateAllowedSandboxProvidersItem] | Unset = UNSET
    expires_at: datetime.datetime | None | Unset = UNSET
    max_requests: int | None | Unset = UNSET
    max_tokens: int | None | Unset = UNSET
    limit: float | None | Unset = UNSET
    limit_action: (
        KeyCreateLimitActionType1 | KeyCreateLimitActionType2Type1 | KeyCreateLimitActionType3Type1 | None | Unset
    ) = UNSET
    max_sandboxes: int | None | Unset = UNSET
    limit_reset: (
        KeyCreateLimitResetType1 | KeyCreateLimitResetType2Type1 | KeyCreateLimitResetType3Type1 | None | Unset
    ) = UNSET
    last4: str | Unset = UNSET
    disabled: bool | Unset = UNSET
    requests_used: int | Unset = UNSET
    tokens_used: int | Unset = UNSET
    usage: float | None | Unset = UNSET
    limit_remaining: float | None | Unset = UNSET
    requests_remaining: int | None | Unset = UNSET
    tokens_remaining: int | None | Unset = UNSET
    last_used_at: datetime.datetime | None | Unset = UNSET
    limit_reset_at: datetime.datetime | None | Unset = UNSET
    parent_key_id: None | str | Unset = UNSET
    revoked_at: datetime.datetime | None | Unset = UNSET
    previous_secret_expires_at: datetime.datetime | None | Unset = UNSET
    created_by_user_id: None | str | Unset = UNSET
    secret: str | Unset = _attrs_field(default=UNSET, repr=False)
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        project_id = self.project_id

        id = self.id

        created_at = self.created_at.isoformat()

        name = self.name

        scopes: list[str] | Unset = UNSET
        if not isinstance(self.scopes, Unset):
            scopes = []
            for scopes_item_data in self.scopes:
                scopes_item = scopes_item_data.value
                scopes.append(scopes_item)

        allowed_models: list[str] | Unset = UNSET
        if not isinstance(self.allowed_models, Unset):
            allowed_models = self.allowed_models

        allowed_providers: list[str] | Unset = UNSET
        if not isinstance(self.allowed_providers, Unset):
            allowed_providers = []
            for allowed_providers_item_data in self.allowed_providers:
                allowed_providers_item = allowed_providers_item_data.value
                allowed_providers.append(allowed_providers_item)

        allowed_sandbox_providers: list[str] | Unset = UNSET
        if not isinstance(self.allowed_sandbox_providers, Unset):
            allowed_sandbox_providers = []
            for allowed_sandbox_providers_item_data in self.allowed_sandbox_providers:
                allowed_sandbox_providers_item = allowed_sandbox_providers_item_data.value
                allowed_sandbox_providers.append(allowed_sandbox_providers_item)

        expires_at: None | str | Unset
        if isinstance(self.expires_at, Unset):
            expires_at = UNSET
        elif isinstance(self.expires_at, datetime.datetime):
            expires_at = self.expires_at.isoformat()
        else:
            expires_at = self.expires_at

        max_requests: int | None | Unset
        if isinstance(self.max_requests, Unset):
            max_requests = UNSET
        else:
            max_requests = self.max_requests

        max_tokens: int | None | Unset
        if isinstance(self.max_tokens, Unset):
            max_tokens = UNSET
        else:
            max_tokens = self.max_tokens

        limit: float | None | Unset
        if isinstance(self.limit, Unset):
            limit = UNSET
        else:
            limit = self.limit

        limit_action: None | str | Unset
        if isinstance(self.limit_action, Unset):
            limit_action = UNSET
        elif isinstance(self.limit_action, KeyCreateLimitActionType1):
            limit_action = self.limit_action.value
        elif isinstance(self.limit_action, KeyCreateLimitActionType2Type1):
            limit_action = self.limit_action.value
        elif isinstance(self.limit_action, KeyCreateLimitActionType3Type1):
            limit_action = self.limit_action.value
        else:
            limit_action = self.limit_action

        max_sandboxes: int | None | Unset
        if isinstance(self.max_sandboxes, Unset):
            max_sandboxes = UNSET
        else:
            max_sandboxes = self.max_sandboxes

        limit_reset: None | str | Unset
        if isinstance(self.limit_reset, Unset):
            limit_reset = UNSET
        elif isinstance(self.limit_reset, KeyCreateLimitResetType1):
            limit_reset = self.limit_reset.value
        elif isinstance(self.limit_reset, KeyCreateLimitResetType2Type1):
            limit_reset = self.limit_reset.value
        elif isinstance(self.limit_reset, KeyCreateLimitResetType3Type1):
            limit_reset = self.limit_reset.value
        else:
            limit_reset = self.limit_reset

        last4 = self.last4

        disabled = self.disabled

        requests_used = self.requests_used

        tokens_used = self.tokens_used

        usage: float | None | Unset
        if isinstance(self.usage, Unset):
            usage = UNSET
        else:
            usage = self.usage

        limit_remaining: float | None | Unset
        if isinstance(self.limit_remaining, Unset):
            limit_remaining = UNSET
        else:
            limit_remaining = self.limit_remaining

        requests_remaining: int | None | Unset
        if isinstance(self.requests_remaining, Unset):
            requests_remaining = UNSET
        else:
            requests_remaining = self.requests_remaining

        tokens_remaining: int | None | Unset
        if isinstance(self.tokens_remaining, Unset):
            tokens_remaining = UNSET
        else:
            tokens_remaining = self.tokens_remaining

        last_used_at: None | str | Unset
        if isinstance(self.last_used_at, Unset):
            last_used_at = UNSET
        elif isinstance(self.last_used_at, datetime.datetime):
            last_used_at = self.last_used_at.isoformat()
        else:
            last_used_at = self.last_used_at

        limit_reset_at: None | str | Unset
        if isinstance(self.limit_reset_at, Unset):
            limit_reset_at = UNSET
        elif isinstance(self.limit_reset_at, datetime.datetime):
            limit_reset_at = self.limit_reset_at.isoformat()
        else:
            limit_reset_at = self.limit_reset_at

        parent_key_id: None | str | Unset
        if isinstance(self.parent_key_id, Unset):
            parent_key_id = UNSET
        else:
            parent_key_id = self.parent_key_id

        revoked_at: None | str | Unset
        if isinstance(self.revoked_at, Unset):
            revoked_at = UNSET
        elif isinstance(self.revoked_at, datetime.datetime):
            revoked_at = self.revoked_at.isoformat()
        else:
            revoked_at = self.revoked_at

        previous_secret_expires_at: None | str | Unset
        if isinstance(self.previous_secret_expires_at, Unset):
            previous_secret_expires_at = UNSET
        elif isinstance(self.previous_secret_expires_at, datetime.datetime):
            previous_secret_expires_at = self.previous_secret_expires_at.isoformat()
        else:
            previous_secret_expires_at = self.previous_secret_expires_at

        created_by_user_id: None | str | Unset
        if isinstance(self.created_by_user_id, Unset):
            created_by_user_id = UNSET
        else:
            created_by_user_id = self.created_by_user_id

        secret = self.secret

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "project_id": project_id,
                "id": id,
                "created_at": created_at,
            }
        )
        if name is not UNSET:
            field_dict["name"] = name
        if scopes is not UNSET:
            field_dict["scopes"] = scopes
        if allowed_models is not UNSET:
            field_dict["allowed_models"] = allowed_models
        if allowed_providers is not UNSET:
            field_dict["allowed_providers"] = allowed_providers
        if allowed_sandbox_providers is not UNSET:
            field_dict["allowed_sandbox_providers"] = allowed_sandbox_providers
        if expires_at is not UNSET:
            field_dict["expires_at"] = expires_at
        if max_requests is not UNSET:
            field_dict["max_requests"] = max_requests
        if max_tokens is not UNSET:
            field_dict["max_tokens"] = max_tokens
        if limit is not UNSET:
            field_dict["limit"] = limit
        if limit_action is not UNSET:
            field_dict["limit_action"] = limit_action
        if max_sandboxes is not UNSET:
            field_dict["max_sandboxes"] = max_sandboxes
        if limit_reset is not UNSET:
            field_dict["limit_reset"] = limit_reset
        if last4 is not UNSET:
            field_dict["last4"] = last4
        if disabled is not UNSET:
            field_dict["disabled"] = disabled
        if requests_used is not UNSET:
            field_dict["requests_used"] = requests_used
        if tokens_used is not UNSET:
            field_dict["tokens_used"] = tokens_used
        if usage is not UNSET:
            field_dict["usage"] = usage
        if limit_remaining is not UNSET:
            field_dict["limit_remaining"] = limit_remaining
        if requests_remaining is not UNSET:
            field_dict["requests_remaining"] = requests_remaining
        if tokens_remaining is not UNSET:
            field_dict["tokens_remaining"] = tokens_remaining
        if last_used_at is not UNSET:
            field_dict["last_used_at"] = last_used_at
        if limit_reset_at is not UNSET:
            field_dict["limit_reset_at"] = limit_reset_at
        if parent_key_id is not UNSET:
            field_dict["parent_key_id"] = parent_key_id
        if revoked_at is not UNSET:
            field_dict["revoked_at"] = revoked_at
        if previous_secret_expires_at is not UNSET:
            field_dict["previous_secret_expires_at"] = previous_secret_expires_at
        if created_by_user_id is not UNSET:
            field_dict["created_by_user_id"] = created_by_user_id
        if secret is not UNSET:
            field_dict["secret"] = secret

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        project_id = d.pop("project_id")

        id = d.pop("id")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        name = d.pop("name", UNSET)

        _scopes = d.pop("scopes", UNSET)
        scopes: list[KeyCreateScopesItem] | Unset = UNSET
        if _scopes is not UNSET:
            scopes = []
            for scopes_item_data in _scopes:
                scopes_item = KeyCreateScopesItem(scopes_item_data)

                scopes.append(scopes_item)

        allowed_models = cast(list[str], d.pop("allowed_models", UNSET))

        _allowed_providers = d.pop("allowed_providers", UNSET)
        allowed_providers: list[KeyCreateAllowedProvidersItem] | Unset = UNSET
        if _allowed_providers is not UNSET:
            allowed_providers = []
            for allowed_providers_item_data in _allowed_providers:
                allowed_providers_item = KeyCreateAllowedProvidersItem(allowed_providers_item_data)

                allowed_providers.append(allowed_providers_item)

        _allowed_sandbox_providers = d.pop("allowed_sandbox_providers", UNSET)
        allowed_sandbox_providers: list[KeyCreateAllowedSandboxProvidersItem] | Unset = UNSET
        if _allowed_sandbox_providers is not UNSET:
            allowed_sandbox_providers = []
            for allowed_sandbox_providers_item_data in _allowed_sandbox_providers:
                allowed_sandbox_providers_item = KeyCreateAllowedSandboxProvidersItem(
                    allowed_sandbox_providers_item_data
                )

                allowed_sandbox_providers.append(allowed_sandbox_providers_item)

        def _parse_expires_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expires_at_type_0 = datetime.datetime.fromisoformat(data)

                return expires_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        expires_at = _parse_expires_at(d.pop("expires_at", UNSET))

        def _parse_max_requests(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_requests = _parse_max_requests(d.pop("max_requests", UNSET))

        def _parse_max_tokens(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_tokens = _parse_max_tokens(d.pop("max_tokens", UNSET))

        def _parse_limit(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        limit = _parse_limit(d.pop("limit", UNSET))

        def _parse_limit_action(
            data: object,
        ) -> KeyCreateLimitActionType1 | KeyCreateLimitActionType2Type1 | KeyCreateLimitActionType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                limit_action_type_1 = KeyCreateLimitActionType1(data)

                return limit_action_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                limit_action_type_2_type_1 = KeyCreateLimitActionType2Type1(data)

                return limit_action_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                limit_action_type_3_type_1 = KeyCreateLimitActionType3Type1(data)

                return limit_action_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                KeyCreateLimitActionType1
                | KeyCreateLimitActionType2Type1
                | KeyCreateLimitActionType3Type1
                | None
                | Unset,
                data,
            )

        limit_action = _parse_limit_action(d.pop("limit_action", UNSET))

        def _parse_max_sandboxes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_sandboxes = _parse_max_sandboxes(d.pop("max_sandboxes", UNSET))

        def _parse_limit_reset(
            data: object,
        ) -> KeyCreateLimitResetType1 | KeyCreateLimitResetType2Type1 | KeyCreateLimitResetType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                limit_reset_type_1 = KeyCreateLimitResetType1(data)

                return limit_reset_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                limit_reset_type_2_type_1 = KeyCreateLimitResetType2Type1(data)

                return limit_reset_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                limit_reset_type_3_type_1 = KeyCreateLimitResetType3Type1(data)

                return limit_reset_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                KeyCreateLimitResetType1 | KeyCreateLimitResetType2Type1 | KeyCreateLimitResetType3Type1 | None | Unset,
                data,
            )

        limit_reset = _parse_limit_reset(d.pop("limit_reset", UNSET))

        last4 = d.pop("last4", UNSET)

        disabled = d.pop("disabled", UNSET)

        requests_used = d.pop("requests_used", UNSET)

        tokens_used = d.pop("tokens_used", UNSET)

        def _parse_usage(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        usage = _parse_usage(d.pop("usage", UNSET))

        def _parse_limit_remaining(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        limit_remaining = _parse_limit_remaining(d.pop("limit_remaining", UNSET))

        def _parse_requests_remaining(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        requests_remaining = _parse_requests_remaining(d.pop("requests_remaining", UNSET))

        def _parse_tokens_remaining(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        tokens_remaining = _parse_tokens_remaining(d.pop("tokens_remaining", UNSET))

        def _parse_last_used_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_used_at_type_0 = datetime.datetime.fromisoformat(data)

                return last_used_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_used_at = _parse_last_used_at(d.pop("last_used_at", UNSET))

        def _parse_limit_reset_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                limit_reset_at_type_0 = datetime.datetime.fromisoformat(data)

                return limit_reset_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        limit_reset_at = _parse_limit_reset_at(d.pop("limit_reset_at", UNSET))

        def _parse_parent_key_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        parent_key_id = _parse_parent_key_id(d.pop("parent_key_id", UNSET))

        def _parse_revoked_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                revoked_at_type_0 = datetime.datetime.fromisoformat(data)

                return revoked_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        revoked_at = _parse_revoked_at(d.pop("revoked_at", UNSET))

        def _parse_previous_secret_expires_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                previous_secret_expires_at_type_0 = datetime.datetime.fromisoformat(data)

                return previous_secret_expires_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        previous_secret_expires_at = _parse_previous_secret_expires_at(d.pop("previous_secret_expires_at", UNSET))

        def _parse_created_by_user_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        created_by_user_id = _parse_created_by_user_id(d.pop("created_by_user_id", UNSET))

        secret = d.pop("secret", UNSET)

        create_key_response_201 = cls(
            project_id=project_id,
            id=id,
            created_at=created_at,
            name=name,
            scopes=scopes,
            allowed_models=allowed_models,
            allowed_providers=allowed_providers,
            allowed_sandbox_providers=allowed_sandbox_providers,
            expires_at=expires_at,
            max_requests=max_requests,
            max_tokens=max_tokens,
            limit=limit,
            limit_action=limit_action,
            max_sandboxes=max_sandboxes,
            limit_reset=limit_reset,
            last4=last4,
            disabled=disabled,
            requests_used=requests_used,
            tokens_used=tokens_used,
            usage=usage,
            limit_remaining=limit_remaining,
            requests_remaining=requests_remaining,
            tokens_remaining=tokens_remaining,
            last_used_at=last_used_at,
            limit_reset_at=limit_reset_at,
            parent_key_id=parent_key_id,
            revoked_at=revoked_at,
            previous_secret_expires_at=previous_secret_expires_at,
            created_by_user_id=created_by_user_id,
            secret=secret,
        )

        create_key_response_201.additional_properties = d
        return create_key_response_201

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
