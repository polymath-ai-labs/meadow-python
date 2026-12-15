from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.update_ci_installation_request_isolation_policy import UpdateCIInstallationRequestIsolationPolicy
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ci_provider_policy import CIProviderPolicy


T = TypeVar("T", bound="UpdateCIInstallationRequest")


@_attrs_define
class UpdateCIInstallationRequest:
    """
    Attributes:
        enabled (bool | Unset):
        paused (bool | Unset):
        provider_policy (CIProviderPolicy | Unset):
        isolation_policy (UpdateCIInstallationRequestIsolationPolicy | Unset):
        concurrency_cap (int | Unset):
        max_runtime_seconds (int | Unset):
        allow_fork_prs (bool | Unset):
        ci_api_key_id (None | str | Unset):
    """

    enabled: bool | Unset = UNSET
    paused: bool | Unset = UNSET
    provider_policy: CIProviderPolicy | Unset = UNSET
    isolation_policy: UpdateCIInstallationRequestIsolationPolicy | Unset = UNSET
    concurrency_cap: int | Unset = UNSET
    max_runtime_seconds: int | Unset = UNSET
    allow_fork_prs: bool | Unset = UNSET
    ci_api_key_id: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        enabled = self.enabled

        paused = self.paused

        provider_policy: dict[str, Any] | Unset = UNSET
        if not isinstance(self.provider_policy, Unset):
            provider_policy = self.provider_policy.to_dict()

        isolation_policy: str | Unset = UNSET
        if not isinstance(self.isolation_policy, Unset):
            isolation_policy = self.isolation_policy.value

        concurrency_cap = self.concurrency_cap

        max_runtime_seconds = self.max_runtime_seconds

        allow_fork_prs = self.allow_fork_prs

        ci_api_key_id: None | str | Unset
        if isinstance(self.ci_api_key_id, Unset):
            ci_api_key_id = UNSET
        else:
            ci_api_key_id = self.ci_api_key_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if paused is not UNSET:
            field_dict["paused"] = paused
        if provider_policy is not UNSET:
            field_dict["provider_policy"] = provider_policy
        if isolation_policy is not UNSET:
            field_dict["isolation_policy"] = isolation_policy
        if concurrency_cap is not UNSET:
            field_dict["concurrency_cap"] = concurrency_cap
        if max_runtime_seconds is not UNSET:
            field_dict["max_runtime_seconds"] = max_runtime_seconds
        if allow_fork_prs is not UNSET:
            field_dict["allow_fork_prs"] = allow_fork_prs
        if ci_api_key_id is not UNSET:
            field_dict["ci_api_key_id"] = ci_api_key_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ci_provider_policy import CIProviderPolicy  # noqa: PLC0415

        d = dict(src_dict)
        enabled = d.pop("enabled", UNSET)

        paused = d.pop("paused", UNSET)

        _provider_policy = d.pop("provider_policy", UNSET)
        provider_policy: CIProviderPolicy | Unset
        if isinstance(_provider_policy, Unset):
            provider_policy = UNSET
        else:
            provider_policy = CIProviderPolicy.from_dict(_provider_policy)

        _isolation_policy = d.pop("isolation_policy", UNSET)
        isolation_policy: UpdateCIInstallationRequestIsolationPolicy | Unset
        if isinstance(_isolation_policy, Unset):
            isolation_policy = UNSET
        else:
            isolation_policy = UpdateCIInstallationRequestIsolationPolicy(_isolation_policy)

        concurrency_cap = d.pop("concurrency_cap", UNSET)

        max_runtime_seconds = d.pop("max_runtime_seconds", UNSET)

        allow_fork_prs = d.pop("allow_fork_prs", UNSET)

        def _parse_ci_api_key_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ci_api_key_id = _parse_ci_api_key_id(d.pop("ci_api_key_id", UNSET))

        update_ci_installation_request = cls(
            enabled=enabled,
            paused=paused,
            provider_policy=provider_policy,
            isolation_policy=isolation_policy,
            concurrency_cap=concurrency_cap,
            max_runtime_seconds=max_runtime_seconds,
            allow_fork_prs=allow_fork_prs,
            ci_api_key_id=ci_api_key_id,
        )

        update_ci_installation_request.additional_properties = d
        return update_ci_installation_request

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
