from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.key_allowed_provider import KeyAllowedProvider
from ..models.key_allowed_sandbox_provider import KeyAllowedSandboxProvider
from ..models.key_limit_action import KeyLimitAction
from ..models.key_limit_reset import KeyLimitReset
from ..models.key_tool_hold import KeyToolHold
from ..types import UNSET, Unset

T = TypeVar("T", bound="KeyUpdate")


@_attrs_define
class KeyUpdate:
    """The fields of a key that can be changed. Every field is optional. A field left out is not changed.

    Attributes:
        name (None | str | Unset): A label for people, at most 128 characters after trimming. Null, or only spaces,
            clears it.
        disabled (bool | Unset): True switches the key off: it and every key minted from it return 401 until it is set
            to false. Cannot be null.
        max_requests (int | None | Unset): The new request limit. Null removes the limit. It cannot be higher than the
            limit of the key that minted this key.
        max_tokens (int | None | Unset): The new token limit. Null removes the limit. It cannot be higher than the limit
            of the key that minted this key.
        limit (float | None | Unset): The new dollar limit, written as on `POST /v1/keys`. Null removes the limit. It
            cannot be higher than the `limit` of the key that minted this key. Dollars already counted in the current period
            stay counted. A key that had no dollar limit in its chain starts counting at 0.
        limit_action (KeyLimitAction | None | Unset): What happens to running sandboxes when the `limit` is spent. Null
            leaves them running. See `limit_action` on `POST /v1/keys`. Setting `stop_sandboxes` or `pause_sandboxes` on a
            key whose limit is already spent acts on its running sandboxes within about a minute.
        max_sandboxes (int | None | Unset): The new cap on sandboxes alive at once. Null removes the cap. It cannot be
            higher than the cap of the key that minted this key. Lowering it below the number alive ends no sandbox: it
            stops new creates until enough have ended.
        default_output_cap (int | None | Unset): The new output token cap for model calls that set none. Null removes
            it. See `default_output_cap` on `POST /v1/keys`. A call already running keeps the cap it was sent with.
        max_egress_gb (float | None | Unset): The new egress cap per sandbox, in GB. Null removes it. See
            `max_egress_gb` on `POST /v1/keys`. Running sandboxes of the key get the new cap at their next reading.
        tool_hold (KeyToolHold | Unset): The new `tool_hold`. See `tool_hold` on `POST /v1/keys`. `estimated` makes
            the key's dollar `limit` hard for model tokens and advisory for server
            tools: a call can cost more than it held, calls in flight together can pass
            what is left, and there is no promised maximum overage. Only an owner or
            admin, or a key with the `admin` scope other than this key, may set
            `estimated`, and only on a key with its own `limit` (in this request or
            already). A member gets 403 `role_not_allowed`. A key above with a `limit`
            and `strict`, or a budget with `hard_limit` on the key's project or
            account, returns 409 `tool_hold_strict_above`. `strict` can always be set.
            A change writes the audit entry `api_key.tool_hold_changed`. A call already
            running keeps the hold it was admitted with.
        zdr (bool | Unset): The key's own zero data retention setting. See `zdr` on `POST /v1/keys`. False does not turn
            off ZDR the key inherits from a key above it or from its project. Each change is in the audit log with the value
            before and after.
        spend_headers (bool | Unset): When true, model call responses made with this key emit the `x-meadow-key-*`
            spend-visibility headers for this key's own spend and limit. Cannot be null.
        limit_reset (KeyLimitReset | None | Unset): When the counters reset. Null means no reset. See `limit_reset` on
            `POST /v1/keys`.
        allowed_models (list[str] | None | Unset): The new list of models the key may call, written as on `POST
            /v1/keys`. Null
            removes the list. An empty list returns 400. It must stay within the lists
            of the keys above this key and of the calling key, so a key can narrow
            itself and never widen itself. The change holds every key minted from this
            one from its next call. A call already running keeps the route it planned.
        allowed_providers (list[KeyAllowedProvider] | None | Unset): The new list of model providers, with the rules of
            `allowed_models` here. Null removes the list.
        allowed_sandbox_providers (list[KeyAllowedSandboxProvider] | None | Unset): The new list of sandbox providers,
            with the rules of `allowed_models` here. Null removes the list.
    """

    name: None | str | Unset = UNSET
    disabled: bool | Unset = UNSET
    max_requests: int | None | Unset = UNSET
    max_tokens: int | None | Unset = UNSET
    limit: float | None | Unset = UNSET
    limit_action: KeyLimitAction | None | Unset = UNSET
    max_sandboxes: int | None | Unset = UNSET
    default_output_cap: int | None | Unset = UNSET
    max_egress_gb: float | None | Unset = UNSET
    tool_hold: KeyToolHold | Unset = UNSET
    zdr: bool | Unset = UNSET
    spend_headers: bool | Unset = UNSET
    limit_reset: KeyLimitReset | None | Unset = UNSET
    allowed_models: list[str] | None | Unset = UNSET
    allowed_providers: list[KeyAllowedProvider] | None | Unset = UNSET
    allowed_sandbox_providers: list[KeyAllowedSandboxProvider] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        disabled = self.disabled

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
        elif isinstance(self.limit_action, KeyLimitAction):
            limit_action = self.limit_action.value
        else:
            limit_action = self.limit_action

        max_sandboxes: int | None | Unset
        if isinstance(self.max_sandboxes, Unset):
            max_sandboxes = UNSET
        else:
            max_sandboxes = self.max_sandboxes

        default_output_cap: int | None | Unset
        if isinstance(self.default_output_cap, Unset):
            default_output_cap = UNSET
        else:
            default_output_cap = self.default_output_cap

        max_egress_gb: float | None | Unset
        if isinstance(self.max_egress_gb, Unset):
            max_egress_gb = UNSET
        else:
            max_egress_gb = self.max_egress_gb

        tool_hold: str | Unset = UNSET
        if not isinstance(self.tool_hold, Unset):
            tool_hold = self.tool_hold.value

        zdr = self.zdr

        spend_headers = self.spend_headers

        limit_reset: None | str | Unset
        if isinstance(self.limit_reset, Unset):
            limit_reset = UNSET
        elif isinstance(self.limit_reset, KeyLimitReset):
            limit_reset = self.limit_reset.value
        else:
            limit_reset = self.limit_reset

        allowed_models: list[str] | None | Unset
        if isinstance(self.allowed_models, Unset):
            allowed_models = UNSET
        elif isinstance(self.allowed_models, list):
            allowed_models = self.allowed_models

        else:
            allowed_models = self.allowed_models

        allowed_providers: list[str] | None | Unset
        if isinstance(self.allowed_providers, Unset):
            allowed_providers = UNSET
        elif isinstance(self.allowed_providers, list):
            allowed_providers = []
            for allowed_providers_type_0_item_data in self.allowed_providers:
                allowed_providers_type_0_item = allowed_providers_type_0_item_data.value
                allowed_providers.append(allowed_providers_type_0_item)

        else:
            allowed_providers = self.allowed_providers

        allowed_sandbox_providers: list[str] | None | Unset
        if isinstance(self.allowed_sandbox_providers, Unset):
            allowed_sandbox_providers = UNSET
        elif isinstance(self.allowed_sandbox_providers, list):
            allowed_sandbox_providers = []
            for allowed_sandbox_providers_type_0_item_data in self.allowed_sandbox_providers:
                allowed_sandbox_providers_type_0_item = allowed_sandbox_providers_type_0_item_data.value
                allowed_sandbox_providers.append(allowed_sandbox_providers_type_0_item)

        else:
            allowed_sandbox_providers = self.allowed_sandbox_providers

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if disabled is not UNSET:
            field_dict["disabled"] = disabled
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
        if default_output_cap is not UNSET:
            field_dict["default_output_cap"] = default_output_cap
        if max_egress_gb is not UNSET:
            field_dict["max_egress_gb"] = max_egress_gb
        if tool_hold is not UNSET:
            field_dict["tool_hold"] = tool_hold
        if zdr is not UNSET:
            field_dict["zdr"] = zdr
        if spend_headers is not UNSET:
            field_dict["spend_headers"] = spend_headers
        if limit_reset is not UNSET:
            field_dict["limit_reset"] = limit_reset
        if allowed_models is not UNSET:
            field_dict["allowed_models"] = allowed_models
        if allowed_providers is not UNSET:
            field_dict["allowed_providers"] = allowed_providers
        if allowed_sandbox_providers is not UNSET:
            field_dict["allowed_sandbox_providers"] = allowed_sandbox_providers

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        disabled = d.pop("disabled", UNSET)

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

        def _parse_limit_action(data: object) -> KeyLimitAction | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                limit_action_type_1 = KeyLimitAction(data)

                return limit_action_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(KeyLimitAction | None | Unset, data)

        limit_action = _parse_limit_action(d.pop("limit_action", UNSET))

        def _parse_max_sandboxes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_sandboxes = _parse_max_sandboxes(d.pop("max_sandboxes", UNSET))

        def _parse_default_output_cap(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        default_output_cap = _parse_default_output_cap(d.pop("default_output_cap", UNSET))

        def _parse_max_egress_gb(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        max_egress_gb = _parse_max_egress_gb(d.pop("max_egress_gb", UNSET))

        _tool_hold = d.pop("tool_hold", UNSET)
        tool_hold: KeyToolHold | Unset
        if isinstance(_tool_hold, Unset):
            tool_hold = UNSET
        else:
            tool_hold = KeyToolHold(_tool_hold)

        zdr = d.pop("zdr", UNSET)

        spend_headers = d.pop("spend_headers", UNSET)

        def _parse_limit_reset(data: object) -> KeyLimitReset | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                limit_reset_type_1 = KeyLimitReset(data)

                return limit_reset_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(KeyLimitReset | None | Unset, data)

        limit_reset = _parse_limit_reset(d.pop("limit_reset", UNSET))

        def _parse_allowed_models(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                allowed_models_type_0 = cast(list[str], data)

                return allowed_models_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        allowed_models = _parse_allowed_models(d.pop("allowed_models", UNSET))

        def _parse_allowed_providers(data: object) -> list[KeyAllowedProvider] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                allowed_providers_type_0 = []
                _allowed_providers_type_0 = data
                for allowed_providers_type_0_item_data in _allowed_providers_type_0:
                    allowed_providers_type_0_item = KeyAllowedProvider(allowed_providers_type_0_item_data)

                    allowed_providers_type_0.append(allowed_providers_type_0_item)

                return allowed_providers_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[KeyAllowedProvider] | None | Unset, data)

        allowed_providers = _parse_allowed_providers(d.pop("allowed_providers", UNSET))

        def _parse_allowed_sandbox_providers(data: object) -> list[KeyAllowedSandboxProvider] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                allowed_sandbox_providers_type_0 = []
                _allowed_sandbox_providers_type_0 = data
                for allowed_sandbox_providers_type_0_item_data in _allowed_sandbox_providers_type_0:
                    allowed_sandbox_providers_type_0_item = KeyAllowedSandboxProvider(
                        allowed_sandbox_providers_type_0_item_data
                    )

                    allowed_sandbox_providers_type_0.append(allowed_sandbox_providers_type_0_item)

                return allowed_sandbox_providers_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[KeyAllowedSandboxProvider] | None | Unset, data)

        allowed_sandbox_providers = _parse_allowed_sandbox_providers(d.pop("allowed_sandbox_providers", UNSET))

        key_update = cls(
            name=name,
            disabled=disabled,
            max_requests=max_requests,
            max_tokens=max_tokens,
            limit=limit,
            limit_action=limit_action,
            max_sandboxes=max_sandboxes,
            default_output_cap=default_output_cap,
            max_egress_gb=max_egress_gb,
            tool_hold=tool_hold,
            zdr=zdr,
            spend_headers=spend_headers,
            limit_reset=limit_reset,
            allowed_models=allowed_models,
            allowed_providers=allowed_providers,
            allowed_sandbox_providers=allowed_sandbox_providers,
        )

        key_update.additional_properties = d
        return key_update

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
