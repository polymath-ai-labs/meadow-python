from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.sandbox_failure_reason_type_1 import SandboxFailureReasonType1
from ..models.sandbox_failure_reason_type_2_type_1 import SandboxFailureReasonType2Type1
from ..models.sandbox_failure_reason_type_3_type_1 import SandboxFailureReasonType3Type1
from ..models.sandbox_provider_type_0 import SandboxProviderType0
from ..models.sandbox_status import SandboxStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.attempt import Attempt
    from ..models.network_rules import NetworkRules
    from ..models.resources import Resources
    from ..models.sandbox_cost import SandboxCost
    from ..models.sandbox_labels import SandboxLabels
    from ..models.skipped_provider import SkippedProvider


T = TypeVar("T", bound="Sandbox")


@_attrs_define
class Sandbox:
    """
    Attributes:
        id (str): The sandbox id.
        project_id (str): The project the sandbox belongs to.
        status (SandboxStatus): - `creating`: accepted. Meadow is trying vendors.
            - `running`: ready for exec, file, port, and SSH calls.
            - `terminating`: delete was asked for and the vendor has not confirmed yet.
            - `terminated`: ended by delete, by `timeout_seconds`, by the idle timeout, or by
              the vendor at its own lifetime limit.
            - `failed`: no vendor could create it, or the vendor lost it while it ran. See
              `failure_reason`.
        created_at (datetime.datetime): When the create call was accepted.
        name (None | str | Unset): The label given at create. Null when none was given.
        failure_reason (None | SandboxFailureReasonType1 | SandboxFailureReasonType2Type1 |
            SandboxFailureReasonType3Type1 | Unset): Why the sandbox is `failed`. Null otherwise.

            - `all_providers_failed`: every provider in the route failed, for mixed
              reasons. Read `attempts`.
            - `timeout`: every attempt timed out.
            - `image_pull_failed`: every attempt failed to pull the image.
            - `build_failed`: every attempt failed to build the image.
            - `provider_lost`: the sandbox was running and the provider lost it, for
              example because the image's main command exited on Modal.
            - `internal`: Meadow failed.
        provider (None | SandboxProviderType0 | Unset): The provider hosting the sandbox. Null until one accepts it.
        provider_sandbox_id (None | str | Unset): The vendor's own id, for finding the sandbox in their dashboard.
        attempts (list[Attempt] | Unset): Every try to create the sandbox, in order. Empty until the first try ends.
        skipped_providers (list[SkippedProvider] | Unset): Providers Meadow moved to the end of the route because their
            circuit breaker
            was open (`sandbox_health` on `GET /v1/provider-keys`), in the order it moved
            them. Empty when the route was tried as written. A moved provider is still
            tried if every provider before it fails, and then it also appears in
            `attempts`.

            The order is decided when the create is about to try a provider, after
            `POST /v1/sandboxes` has answered 202. So this list is filled on the answer
            of a `wait=true` create, on `GET /v1/sandboxes/{sandbox_id}` and in webhook
            events, and is empty on the first 202 of a create that does not wait.
        resources (Resources | Unset): The size of the sandbox. Unknown fields return 400.
        labels (SandboxLabels | Unset): The labels given at create. Empty when none were given.
        ports (list[int] | Unset): The ports listed at create.
        ssh (bool | Unset): Whether SSH was asked for at create.
        network (NetworkRules | None | Unset): The outbound network rules in force: the rules given at create, or the
            rules
            of the last `PATCH /v1/sandboxes/{sandbox_id}`. All three fields are always
            present. Null for a sandbox created before Meadow recorded the rules.
        started_at (datetime.datetime | None | Unset): When the sandbox became `running`. Null before that.
        expires_at (datetime.datetime | None | Unset): When `timeout_seconds` ends the sandbox: `started_at` plus the
            timeout. Null until it is running.
        terminated_at (datetime.datetime | None | Unset): When the sandbox became `terminated`. Null otherwise.
        cost (SandboxCost | Unset): What the vendor billed for this sandbox, as the vendor reports it. Returned by
            `GET /v1/sandboxes/{sandbox_id}` and `GET /v1/sandboxes`, and left out of the
            other sandbox responses. It covers every vendor sandbox the create started, a
            provider that Meadow moved on from included. Meadow states no cost of its own
            for a sandbox: no list price times time, and nothing while the sandbox runs.

            - `provider_reported`: `cost` is the sum of what the vendor billed, read from
              the vendor after the sandbox ended. Daytona reports dollars per sandbox.
              `cost_reason` is `vendor_never_started` when the vendor billed nothing
              because no sandbox started there.
            - `price_unknown`: `cost` is null. Unknown never means free. `cost_reason`
              says why: `running` (the sandbox has not ended), `awaiting_vendor` (it has
              ended and Meadow has not yet read the vendor's figure: Daytona's is usually
              readable within minutes), `vendor_window_unavailable` (it has ended and
              Meadow can no longer read the vendor's figure: the account stores no key for
              the vendor, or the sandbox ended more than 4 days ago),
              `vendor_reports_no_sandbox_cost` (the vendor bills per app and hour, not per
              sandbox: Modal), or `not_recorded` (no usage
              record exists yet, or the create never reached a vendor). When one vendor
              sandbox of the create has no cost, `cost` is null for the whole sandbox.
    """

    id: str
    project_id: str
    status: SandboxStatus
    created_at: datetime.datetime
    name: None | str | Unset = UNSET
    failure_reason: (
        None | SandboxFailureReasonType1 | SandboxFailureReasonType2Type1 | SandboxFailureReasonType3Type1 | Unset
    ) = UNSET
    provider: None | SandboxProviderType0 | Unset = UNSET
    provider_sandbox_id: None | str | Unset = UNSET
    attempts: list[Attempt] | Unset = UNSET
    skipped_providers: list[SkippedProvider] | Unset = UNSET
    resources: Resources | Unset = UNSET
    labels: SandboxLabels | Unset = UNSET
    ports: list[int] | Unset = UNSET
    ssh: bool | Unset = UNSET
    network: NetworkRules | None | Unset = UNSET
    started_at: datetime.datetime | None | Unset = UNSET
    expires_at: datetime.datetime | None | Unset = UNSET
    terminated_at: datetime.datetime | None | Unset = UNSET
    cost: SandboxCost | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        from ..models.network_rules import NetworkRules  # noqa: PLC0415

        id = self.id

        project_id = self.project_id

        status = self.status.value

        created_at = self.created_at.isoformat()

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        failure_reason: None | str | Unset
        if isinstance(self.failure_reason, Unset):
            failure_reason = UNSET
        elif isinstance(self.failure_reason, SandboxFailureReasonType1):
            failure_reason = self.failure_reason.value
        elif isinstance(self.failure_reason, SandboxFailureReasonType2Type1):
            failure_reason = self.failure_reason.value
        elif isinstance(self.failure_reason, SandboxFailureReasonType3Type1):
            failure_reason = self.failure_reason.value
        else:
            failure_reason = self.failure_reason

        provider: None | str | Unset
        if isinstance(self.provider, Unset):
            provider = UNSET
        elif isinstance(self.provider, SandboxProviderType0):
            provider = self.provider.value
        else:
            provider = self.provider

        provider_sandbox_id: None | str | Unset
        if isinstance(self.provider_sandbox_id, Unset):
            provider_sandbox_id = UNSET
        else:
            provider_sandbox_id = self.provider_sandbox_id

        attempts: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.attempts, Unset):
            attempts = []
            for attempts_item_data in self.attempts:
                attempts_item = attempts_item_data.to_dict()
                attempts.append(attempts_item)

        skipped_providers: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.skipped_providers, Unset):
            skipped_providers = []
            for skipped_providers_item_data in self.skipped_providers:
                skipped_providers_item = skipped_providers_item_data.to_dict()
                skipped_providers.append(skipped_providers_item)

        resources: dict[str, Any] | Unset = UNSET
        if not isinstance(self.resources, Unset):
            resources = self.resources.to_dict()

        labels: dict[str, Any] | Unset = UNSET
        if not isinstance(self.labels, Unset):
            labels = self.labels.to_dict()

        ports: list[int] | Unset = UNSET
        if not isinstance(self.ports, Unset):
            ports = self.ports

        ssh = self.ssh

        network: dict[str, Any] | None | Unset
        if isinstance(self.network, Unset):
            network = UNSET
        elif isinstance(self.network, NetworkRules):
            network = self.network.to_dict()
        else:
            network = self.network

        started_at: None | str | Unset
        if isinstance(self.started_at, Unset):
            started_at = UNSET
        elif isinstance(self.started_at, datetime.datetime):
            started_at = self.started_at.isoformat()
        else:
            started_at = self.started_at

        expires_at: None | str | Unset
        if isinstance(self.expires_at, Unset):
            expires_at = UNSET
        elif isinstance(self.expires_at, datetime.datetime):
            expires_at = self.expires_at.isoformat()
        else:
            expires_at = self.expires_at

        terminated_at: None | str | Unset
        if isinstance(self.terminated_at, Unset):
            terminated_at = UNSET
        elif isinstance(self.terminated_at, datetime.datetime):
            terminated_at = self.terminated_at.isoformat()
        else:
            terminated_at = self.terminated_at

        cost: dict[str, Any] | Unset = UNSET
        if not isinstance(self.cost, Unset):
            cost = self.cost.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "project_id": project_id,
                "status": status,
                "created_at": created_at,
            }
        )
        if name is not UNSET:
            field_dict["name"] = name
        if failure_reason is not UNSET:
            field_dict["failure_reason"] = failure_reason
        if provider is not UNSET:
            field_dict["provider"] = provider
        if provider_sandbox_id is not UNSET:
            field_dict["provider_sandbox_id"] = provider_sandbox_id
        if attempts is not UNSET:
            field_dict["attempts"] = attempts
        if skipped_providers is not UNSET:
            field_dict["skipped_providers"] = skipped_providers
        if resources is not UNSET:
            field_dict["resources"] = resources
        if labels is not UNSET:
            field_dict["labels"] = labels
        if ports is not UNSET:
            field_dict["ports"] = ports
        if ssh is not UNSET:
            field_dict["ssh"] = ssh
        if network is not UNSET:
            field_dict["network"] = network
        if started_at is not UNSET:
            field_dict["started_at"] = started_at
        if expires_at is not UNSET:
            field_dict["expires_at"] = expires_at
        if terminated_at is not UNSET:
            field_dict["terminated_at"] = terminated_at
        if cost is not UNSET:
            field_dict["cost"] = cost

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.attempt import Attempt  # noqa: PLC0415
        from ..models.network_rules import NetworkRules  # noqa: PLC0415
        from ..models.resources import Resources  # noqa: PLC0415
        from ..models.sandbox_cost import SandboxCost  # noqa: PLC0415
        from ..models.sandbox_labels import SandboxLabels  # noqa: PLC0415
        from ..models.skipped_provider import SkippedProvider  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        project_id = d.pop("project_id")

        status = SandboxStatus(d.pop("status"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_failure_reason(
            data: object,
        ) -> None | SandboxFailureReasonType1 | SandboxFailureReasonType2Type1 | SandboxFailureReasonType3Type1 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                failure_reason_type_1 = SandboxFailureReasonType1(data)

                return failure_reason_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                failure_reason_type_2_type_1 = SandboxFailureReasonType2Type1(data)

                return failure_reason_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                failure_reason_type_3_type_1 = SandboxFailureReasonType3Type1(data)

                return failure_reason_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None
                | SandboxFailureReasonType1
                | SandboxFailureReasonType2Type1
                | SandboxFailureReasonType3Type1
                | Unset,
                data,
            )

        failure_reason = _parse_failure_reason(d.pop("failure_reason", UNSET))

        def _parse_provider(data: object) -> None | SandboxProviderType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                provider_type_0 = SandboxProviderType0(data)

                return provider_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SandboxProviderType0 | Unset, data)

        provider = _parse_provider(d.pop("provider", UNSET))

        def _parse_provider_sandbox_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        provider_sandbox_id = _parse_provider_sandbox_id(d.pop("provider_sandbox_id", UNSET))

        _attempts = d.pop("attempts", UNSET)
        attempts: list[Attempt] | Unset = UNSET
        if _attempts is not UNSET:
            attempts = []
            for attempts_item_data in _attempts:
                attempts_item = Attempt.from_dict(attempts_item_data)

                attempts.append(attempts_item)

        _skipped_providers = d.pop("skipped_providers", UNSET)
        skipped_providers: list[SkippedProvider] | Unset = UNSET
        if _skipped_providers is not UNSET:
            skipped_providers = []
            for skipped_providers_item_data in _skipped_providers:
                skipped_providers_item = SkippedProvider.from_dict(skipped_providers_item_data)

                skipped_providers.append(skipped_providers_item)

        _resources = d.pop("resources", UNSET)
        resources: Resources | Unset
        if isinstance(_resources, Unset):
            resources = UNSET
        else:
            resources = Resources.from_dict(_resources)

        _labels = d.pop("labels", UNSET)
        labels: SandboxLabels | Unset
        if isinstance(_labels, Unset):
            labels = UNSET
        else:
            labels = SandboxLabels.from_dict(_labels)

        ports = cast(list[int], d.pop("ports", UNSET))

        ssh = d.pop("ssh", UNSET)

        def _parse_network(data: object) -> NetworkRules | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                network_type_0 = NetworkRules.from_dict(data)

                return network_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(NetworkRules | None | Unset, data)

        network = _parse_network(d.pop("network", UNSET))

        def _parse_started_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                started_at_type_0 = datetime.datetime.fromisoformat(data)

                return started_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        started_at = _parse_started_at(d.pop("started_at", UNSET))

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

        def _parse_terminated_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                terminated_at_type_0 = datetime.datetime.fromisoformat(data)

                return terminated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        terminated_at = _parse_terminated_at(d.pop("terminated_at", UNSET))

        _cost = d.pop("cost", UNSET)
        cost: SandboxCost | Unset
        if isinstance(_cost, Unset):
            cost = UNSET
        else:
            cost = SandboxCost.from_dict(_cost)

        sandbox = cls(
            id=id,
            project_id=project_id,
            status=status,
            created_at=created_at,
            name=name,
            failure_reason=failure_reason,
            provider=provider,
            provider_sandbox_id=provider_sandbox_id,
            attempts=attempts,
            skipped_providers=skipped_providers,
            resources=resources,
            labels=labels,
            ports=ports,
            ssh=ssh,
            network=network,
            started_at=started_at,
            expires_at=expires_at,
            terminated_at=terminated_at,
            cost=cost,
        )

        sandbox.additional_properties = d
        return sandbox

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
