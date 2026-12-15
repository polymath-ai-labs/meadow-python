from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.create_ci_installation_request_isolation_policy import CreateCIInstallationRequestIsolationPolicy
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ci_provider_policy import CIProviderPolicy


T = TypeVar("T", bound="CreateCIInstallationRequest")


@_attrs_define
class CreateCIInstallationRequest:
    """
    Attributes:
        github_installation_id (int):
        github_repo_id (int):
        repo_full_name (str):
        github_user_token (str | Unset): GitHub user-to-server OAuth token proving the caller has installation access
            and repository admin permission. Never logged or stored.
        github_oauth_code (str | Unset): GitHub App OAuth authorization code exchanged once for a user-to-server token
            to verify installation access and repository admin permission. Never logged or stored.
        provider_policy (CIProviderPolicy | Unset):
        isolation_policy (CreateCIInstallationRequestIsolationPolicy | Unset):
        concurrency_cap (int | Unset):
        max_runtime_seconds (int | Unset):
        allow_fork_prs (bool | Unset):
        ci_api_key_id (None | str | Unset):
    """

    github_installation_id: int
    github_repo_id: int
    repo_full_name: str
    github_user_token: str | Unset = _attrs_field(default=UNSET, repr=False)
    github_oauth_code: str | Unset = _attrs_field(default=UNSET, repr=False)
    provider_policy: CIProviderPolicy | Unset = UNSET
    isolation_policy: CreateCIInstallationRequestIsolationPolicy | Unset = UNSET
    concurrency_cap: int | Unset = UNSET
    max_runtime_seconds: int | Unset = UNSET
    allow_fork_prs: bool | Unset = UNSET
    ci_api_key_id: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        github_installation_id = self.github_installation_id

        github_repo_id = self.github_repo_id

        repo_full_name = self.repo_full_name

        github_user_token = self.github_user_token

        github_oauth_code = self.github_oauth_code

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
        field_dict.update(
            {
                "github_installation_id": github_installation_id,
                "github_repo_id": github_repo_id,
                "repo_full_name": repo_full_name,
            }
        )
        if github_user_token is not UNSET:
            field_dict["github_user_token"] = github_user_token
        if github_oauth_code is not UNSET:
            field_dict["github_oauth_code"] = github_oauth_code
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
        github_installation_id = d.pop("github_installation_id")

        github_repo_id = d.pop("github_repo_id")

        repo_full_name = d.pop("repo_full_name")

        github_user_token = d.pop("github_user_token", UNSET)

        github_oauth_code = d.pop("github_oauth_code", UNSET)

        _provider_policy = d.pop("provider_policy", UNSET)
        provider_policy: CIProviderPolicy | Unset
        if isinstance(_provider_policy, Unset):
            provider_policy = UNSET
        else:
            provider_policy = CIProviderPolicy.from_dict(_provider_policy)

        _isolation_policy = d.pop("isolation_policy", UNSET)
        isolation_policy: CreateCIInstallationRequestIsolationPolicy | Unset
        if isinstance(_isolation_policy, Unset):
            isolation_policy = UNSET
        else:
            isolation_policy = CreateCIInstallationRequestIsolationPolicy(_isolation_policy)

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

        create_ci_installation_request = cls(
            github_installation_id=github_installation_id,
            github_repo_id=github_repo_id,
            repo_full_name=repo_full_name,
            github_user_token=github_user_token,
            github_oauth_code=github_oauth_code,
            provider_policy=provider_policy,
            isolation_policy=isolation_policy,
            concurrency_cap=concurrency_cap,
            max_runtime_seconds=max_runtime_seconds,
            allow_fork_prs=allow_fork_prs,
            ci_api_key_id=ci_api_key_id,
        )

        create_ci_installation_request.additional_properties = d
        return create_ci_installation_request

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
