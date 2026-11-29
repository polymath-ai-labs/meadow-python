from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.key_update_allowed_providers_type_0_item import KeyUpdateAllowedProvidersType0Item
from ..models.key_update_allowed_sandbox_providers_type_0_item import KeyUpdateAllowedSandboxProvidersType0Item
from ..models.key_update_limit_action_type_1 import KeyUpdateLimitActionType1
from ..models.key_update_limit_action_type_2_type_1 import KeyUpdateLimitActionType2Type1
from ..models.key_update_limit_action_type_3_type_1 import KeyUpdateLimitActionType3Type1
from ..models.key_update_limit_reset_type_1 import KeyUpdateLimitResetType1
from ..models.key_update_limit_reset_type_2_type_1 import KeyUpdateLimitResetType2Type1
from ..models.key_update_limit_reset_type_3_type_1 import KeyUpdateLimitResetType3Type1
from ..types import UNSET, Unset

T = TypeVar("T", bound="KeyUpdate")


@_attrs_define
class KeyUpdate:
    """The fields of a key that can be changed. Every field is optional. A field left out is not changed.

    Attributes:
        name (None | str | Unset): A label for people. Null clears it.
        disabled (bool | Unset): True switches the key off: it and every key minted from it return 401 until it is set
            to false. Cannot be null.
        max_requests (int | None | Unset): The new request limit. Null removes the limit. It cannot be higher than the
            limit of the key that minted this key.
        max_tokens (int | None | Unset): The new token limit. Null removes the limit. It cannot be higher than the limit
            of the key that minted this key.
        limit (float | None | Unset): The new dollar limit, written as on `POST /v1/keys`. Null removes the limit. It
            cannot be higher than the `limit` of the key that minted this key. Dollars already counted in the current period
            stay counted. A key that had no dollar limit in its chain starts counting at 0.
        limit_action (KeyUpdateLimitActionType1 | KeyUpdateLimitActionType2Type1 | KeyUpdateLimitActionType3Type1 | None
            | Unset): What happens to running sandboxes when the `limit` is spent. Null leaves them running. See
            `limit_action` on `POST /v1/keys`. Setting `stop_sandboxes` on a key whose limit is already spent deletes its
            running sandboxes within about a minute.
        max_sandboxes (int | None | Unset): The new cap on sandboxes alive at once. Null removes the cap. It cannot be
            higher than the cap of the key that minted this key. Lowering it below the number alive ends no sandbox: it
            stops new creates until enough have ended.
        limit_reset (KeyUpdateLimitResetType1 | KeyUpdateLimitResetType2Type1 | KeyUpdateLimitResetType3Type1 | None |
            Unset): When the counters reset. Null means no reset. See `limit_reset` on `POST /v1/keys`.
        allowed_models (list[str] | None | Unset): The new list of models the key may call, written as on `POST
            /v1/keys`. Null
            removes the list. An empty list returns 400. It must stay within the lists
            of the keys above this key and of the calling key, so a key can narrow
            itself and never widen itself. The change holds every key minted from this
            one from its next call. A call already running keeps the route it planned.
        allowed_providers (list[KeyUpdateAllowedProvidersType0Item] | None | Unset): The new list of model providers,
            with the rules of `allowed_models` here. Null removes the list.
        allowed_sandbox_providers (list[KeyUpdateAllowedSandboxProvidersType0Item] | None | Unset): The new list of
            sandbox providers, with the rules of `allowed_models` here. Null removes the list.
    """

    name: None | str | Unset = UNSET
    disabled: bool | Unset = UNSET
    max_requests: int | None | Unset = UNSET
    max_tokens: int | None | Unset = UNSET
    limit: float | None | Unset = UNSET
    limit_action: (
        KeyUpdateLimitActionType1 | KeyUpdateLimitActionType2Type1 | KeyUpdateLimitActionType3Type1 | None | Unset
    ) = UNSET
    max_sandboxes: int | None | Unset = UNSET
    limit_reset: (
        KeyUpdateLimitResetType1 | KeyUpdateLimitResetType2Type1 | KeyUpdateLimitResetType3Type1 | None | Unset
    ) = UNSET
    allowed_models: list[str] | None | Unset = UNSET
    allowed_providers: list[KeyUpdateAllowedProvidersType0Item] | None | Unset = UNSET
    allowed_sandbox_providers: list[KeyUpdateAllowedSandboxProvidersType0Item] | None | Unset = UNSET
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
        elif isinstance(self.limit_action, KeyUpdateLimitActionType1):
            limit_action = self.limit_action.value
        elif isinstance(self.limit_action, KeyUpdateLimitActionType2Type1):
            limit_action = self.limit_action.value
        elif isinstance(self.limit_action, KeyUpdateLimitActionType3Type1):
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
        elif isinstance(self.limit_reset, KeyUpdateLimitResetType1):
            limit_reset = self.limit_reset.value
        elif isinstance(self.limit_reset, KeyUpdateLimitResetType2Type1):
            limit_reset = self.limit_reset.value
        elif isinstance(self.limit_reset, KeyUpdateLimitResetType3Type1):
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

        def _parse_limit_action(
            data: object,
        ) -> KeyUpdateLimitActionType1 | KeyUpdateLimitActionType2Type1 | KeyUpdateLimitActionType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                limit_action_type_1 = KeyUpdateLimitActionType1(data)

                return limit_action_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                limit_action_type_2_type_1 = KeyUpdateLimitActionType2Type1(data)

                return limit_action_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                limit_action_type_3_type_1 = KeyUpdateLimitActionType3Type1(data)

                return limit_action_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                KeyUpdateLimitActionType1
                | KeyUpdateLimitActionType2Type1
                | KeyUpdateLimitActionType3Type1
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
        ) -> KeyUpdateLimitResetType1 | KeyUpdateLimitResetType2Type1 | KeyUpdateLimitResetType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                limit_reset_type_1 = KeyUpdateLimitResetType1(data)

                return limit_reset_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                limit_reset_type_2_type_1 = KeyUpdateLimitResetType2Type1(data)

                return limit_reset_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                limit_reset_type_3_type_1 = KeyUpdateLimitResetType3Type1(data)

                return limit_reset_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                KeyUpdateLimitResetType1 | KeyUpdateLimitResetType2Type1 | KeyUpdateLimitResetType3Type1 | None | Unset,
                data,
            )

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

        def _parse_allowed_providers(data: object) -> list[KeyUpdateAllowedProvidersType0Item] | None | Unset:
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
                    allowed_providers_type_0_item = KeyUpdateAllowedProvidersType0Item(
                        allowed_providers_type_0_item_data
                    )

                    allowed_providers_type_0.append(allowed_providers_type_0_item)

                return allowed_providers_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[KeyUpdateAllowedProvidersType0Item] | None | Unset, data)

        allowed_providers = _parse_allowed_providers(d.pop("allowed_providers", UNSET))

        def _parse_allowed_sandbox_providers(
            data: object,
        ) -> list[KeyUpdateAllowedSandboxProvidersType0Item] | None | Unset:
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
                    allowed_sandbox_providers_type_0_item = KeyUpdateAllowedSandboxProvidersType0Item(
                        allowed_sandbox_providers_type_0_item_data
                    )

                    allowed_sandbox_providers_type_0.append(allowed_sandbox_providers_type_0_item)

                return allowed_sandbox_providers_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[KeyUpdateAllowedSandboxProvidersType0Item] | None | Unset, data)

        allowed_sandbox_providers = _parse_allowed_sandbox_providers(d.pop("allowed_sandbox_providers", UNSET))

        key_update = cls(
            name=name,
            disabled=disabled,
            max_requests=max_requests,
            max_tokens=max_tokens,
            limit=limit,
            limit_action=limit_action,
            max_sandboxes=max_sandboxes,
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
