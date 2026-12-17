from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.key_allowed_machine_provider import KeyAllowedMachineProvider
from ..models.key_allowed_provider import KeyAllowedProvider
from ..models.key_limit_action import KeyLimitAction
from ..models.key_limit_reset import KeyLimitReset
from ..models.key_update_tool_hold import KeyUpdateToolHold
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
        model_limit (float | None | Unset): The new model spend cap, written as on `POST /v1/keys`. Null removes it. It
            cannot be higher than this key's `limit` after the update (400), or than the lower of the minting key's `limit`
            and `model_limit` (403). Dollars already counted in the current period stay counted.
        machine_limit (float | None | Unset): The new machine spend cap, written as on `POST /v1/keys`. Null removes it.
            It cannot be higher than this key's `limit` after the update (400), or than the lower of the minting key's
            `limit` and `machine_limit` (403). Dollars already counted in the current period stay counted.
        limit_action (KeyLimitAction | None | Unset): What happens to running machines when the `limit` or
            `machine_limit` is spent, never `model_limit`. Null leaves them running. See `limit_action` on `POST /v1/keys`.
            Setting `stop_machines` or `pause_machines` on a key whose limit is already spent acts on its running machines
            within about a minute. A key cannot weaken its own: from `stop_machines` to `pause_machines` or null, or from
            `pause_machines` to null, returns 403 `key_grant_exceeds_parent`.
        max_machines (int | None | Unset): The new cap on machines alive at once. Null removes the cap. It cannot be
            higher than the cap of the key that minted this key. Lowering it below the number alive ends no machine: it
            stops new creates until enough have ended.
        default_output_cap (int | None | Unset): The new output token cap for model calls that set none. Null removes
            it. See `default_output_cap` on `POST /v1/keys`. A call already running keeps the cap it was sent with.
        max_egress_gb (float | None | Unset): The new egress cap per machine, in GB. Null removes it. See
            `max_egress_gb` on `POST /v1/keys`. It cannot be higher than the lowest `max_egress_gb` of the keys above this
            key, or of the calling key and the keys above it. A key held to a cap cannot remove its own. Running machines of
            the key get the new cap at their next reading.
        tool_hold (KeyUpdateToolHold | Unset): The new `tool_hold`. See `tool_hold` on `POST /v1/keys`. `estimated`
            makes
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
        allowed_machine_providers (list[KeyAllowedMachineProvider] | None | Unset): The new list of machine providers,
            with the rules of `allowed_models` here. Null removes the list.
        allowed_gpus (list[str] | None | Unset): The new list of allowed GPU types, normalized to canonical names such
            as `H100` or `A100-80GB`. Null removes the list when no ancestor key sets `allowed_gpus`. An empty list returns
            400. A key can only narrow within the lists of the keys above it and the calling key.
        max_gpu_hours (float | None | Unset): The new GPU-hour cap, written as on `POST /v1/keys`. Null removes it
            unless the calling key is changing itself while held to a cap. It cannot be higher than the lowest
            `max_gpu_hours` of the keys above this key (403 `key_grant_exceeds_parent`).
    """

    name: None | str | Unset = UNSET
    disabled: bool | Unset = UNSET
    max_requests: int | None | Unset = UNSET
    max_tokens: int | None | Unset = UNSET
    limit: float | None | Unset = UNSET
    model_limit: float | None | Unset = UNSET
    machine_limit: float | None | Unset = UNSET
    limit_action: KeyLimitAction | None | Unset = UNSET
    max_machines: int | None | Unset = UNSET
    default_output_cap: int | None | Unset = UNSET
    max_egress_gb: float | None | Unset = UNSET
    tool_hold: KeyUpdateToolHold | Unset = UNSET
    zdr: bool | Unset = UNSET
    spend_headers: bool | Unset = UNSET
    limit_reset: KeyLimitReset | None | Unset = UNSET
    allowed_models: list[str] | None | Unset = UNSET
    allowed_providers: list[KeyAllowedProvider] | None | Unset = UNSET
    allowed_machine_providers: list[KeyAllowedMachineProvider] | None | Unset = UNSET
    allowed_gpus: list[str] | None | Unset = UNSET
    max_gpu_hours: float | None | Unset = UNSET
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

        model_limit: float | None | Unset
        if isinstance(self.model_limit, Unset):
            model_limit = UNSET
        else:
            model_limit = self.model_limit

        machine_limit: float | None | Unset
        if isinstance(self.machine_limit, Unset):
            machine_limit = UNSET
        else:
            machine_limit = self.machine_limit

        limit_action: None | str | Unset
        if isinstance(self.limit_action, Unset):
            limit_action = UNSET
        elif isinstance(self.limit_action, KeyLimitAction):
            limit_action = self.limit_action.value
        else:
            limit_action = self.limit_action

        max_machines: int | None | Unset
        if isinstance(self.max_machines, Unset):
            max_machines = UNSET
        else:
            max_machines = self.max_machines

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

        allowed_machine_providers: list[str] | None | Unset
        if isinstance(self.allowed_machine_providers, Unset):
            allowed_machine_providers = UNSET
        elif isinstance(self.allowed_machine_providers, list):
            allowed_machine_providers = []
            for allowed_machine_providers_type_0_item_data in self.allowed_machine_providers:
                allowed_machine_providers_type_0_item = allowed_machine_providers_type_0_item_data.value
                allowed_machine_providers.append(allowed_machine_providers_type_0_item)

        else:
            allowed_machine_providers = self.allowed_machine_providers

        allowed_gpus: list[str] | None | Unset
        if isinstance(self.allowed_gpus, Unset):
            allowed_gpus = UNSET
        elif isinstance(self.allowed_gpus, list):
            allowed_gpus = self.allowed_gpus

        else:
            allowed_gpus = self.allowed_gpus

        max_gpu_hours: float | None | Unset
        if isinstance(self.max_gpu_hours, Unset):
            max_gpu_hours = UNSET
        else:
            max_gpu_hours = self.max_gpu_hours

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
        if model_limit is not UNSET:
            field_dict["model_limit"] = model_limit
        if machine_limit is not UNSET:
            field_dict["machine_limit"] = machine_limit
        if limit_action is not UNSET:
            field_dict["limit_action"] = limit_action
        if max_machines is not UNSET:
            field_dict["max_machines"] = max_machines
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
        if allowed_machine_providers is not UNSET:
            field_dict["allowed_machine_providers"] = allowed_machine_providers
        if allowed_gpus is not UNSET:
            field_dict["allowed_gpus"] = allowed_gpus
        if max_gpu_hours is not UNSET:
            field_dict["max_gpu_hours"] = max_gpu_hours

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

        def _parse_model_limit(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        model_limit = _parse_model_limit(d.pop("model_limit", UNSET))

        def _parse_machine_limit(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        machine_limit = _parse_machine_limit(d.pop("machine_limit", UNSET))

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

        def _parse_max_machines(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_machines = _parse_max_machines(d.pop("max_machines", UNSET))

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
        tool_hold: KeyUpdateToolHold | Unset
        if isinstance(_tool_hold, Unset):
            tool_hold = UNSET
        else:
            tool_hold = KeyUpdateToolHold(_tool_hold)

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

        def _parse_allowed_machine_providers(data: object) -> list[KeyAllowedMachineProvider] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                allowed_machine_providers_type_0 = []
                _allowed_machine_providers_type_0 = data
                for allowed_machine_providers_type_0_item_data in _allowed_machine_providers_type_0:
                    allowed_machine_providers_type_0_item = KeyAllowedMachineProvider(
                        allowed_machine_providers_type_0_item_data
                    )

                    allowed_machine_providers_type_0.append(allowed_machine_providers_type_0_item)

                return allowed_machine_providers_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[KeyAllowedMachineProvider] | None | Unset, data)

        allowed_machine_providers = _parse_allowed_machine_providers(d.pop("allowed_machine_providers", UNSET))

        def _parse_allowed_gpus(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                allowed_gpus_type_0 = cast(list[str], data)

                return allowed_gpus_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        allowed_gpus = _parse_allowed_gpus(d.pop("allowed_gpus", UNSET))

        def _parse_max_gpu_hours(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        max_gpu_hours = _parse_max_gpu_hours(d.pop("max_gpu_hours", UNSET))

        key_update = cls(
            name=name,
            disabled=disabled,
            max_requests=max_requests,
            max_tokens=max_tokens,
            limit=limit,
            model_limit=model_limit,
            machine_limit=machine_limit,
            limit_action=limit_action,
            max_machines=max_machines,
            default_output_cap=default_output_cap,
            max_egress_gb=max_egress_gb,
            tool_hold=tool_hold,
            zdr=zdr,
            spend_headers=spend_headers,
            limit_reset=limit_reset,
            allowed_models=allowed_models,
            allowed_providers=allowed_providers,
            allowed_machine_providers=allowed_machine_providers,
            allowed_gpus=allowed_gpus,
            max_gpu_hours=max_gpu_hours,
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
