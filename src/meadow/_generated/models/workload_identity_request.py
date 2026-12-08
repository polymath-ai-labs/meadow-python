from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.workload_identity_token import WorkloadIdentityToken


T = TypeVar("T", bound="WorkloadIdentityRequest")


@_attrs_define
class WorkloadIdentityRequest:
    """Ask the provider for an identity token that code in the machine can exchange for
    cloud credentials, such as with AWS `AssumeRoleWithWebIdentity`. Send exactly one
    of `modal_oidc` and `tokens`. Needs the `workload_identity` key scope (403
    `scope_missing` without it) and an entry in the `allowed_workload_identities` of
    the provider key the create uses (403 `workload_identity_not_allowed` outside
    it). The route keeps only the provider that issues the asked kind of token. Meadow
    never sees, stores, logs or returns a token or its claims. A machine with workload
    identity cannot be snapshotted or forked, and a create with it cannot ask for
    `always_on` or `memory_snapshot` or send `snapshot_id` (400). Two Meadow projects that use one provider key get
    tokens a cloud trust policy cannot tell
    apart, and credentials exchanged from a token can outlive the machine. No provider
    lists the `workload_identity` capability yet: it is built but not live-tested.
    Behind the feature flag `sandbox-workload-identity`, off by default: while it is
    off, a create or route dry run that sends this field returns 403
    `feature_disabled`.

        Attributes:
            modal_oidc (bool | Unset): Modal's OIDC identity token, in `MODAL_IDENTITY_TOKEN`, with the audience
                `oidc.modal.com`. Needs `allow_modal_oidc` on the Modal key. Refused with a GPU.
            tokens (list[WorkloadIdentityToken] | Unset): E2B's named tokens, at most 5, each for one audience the E2B key
                allows.
    """

    modal_oidc: bool | Unset = UNSET
    tokens: list[WorkloadIdentityToken] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        modal_oidc = self.modal_oidc

        tokens: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.tokens, Unset):
            tokens = []
            for tokens_item_data in self.tokens:
                tokens_item = tokens_item_data.to_dict()
                tokens.append(tokens_item)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if modal_oidc is not UNSET:
            field_dict["modal_oidc"] = modal_oidc
        if tokens is not UNSET:
            field_dict["tokens"] = tokens

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.workload_identity_token import WorkloadIdentityToken  # noqa: PLC0415

        d = dict(src_dict)
        modal_oidc = d.pop("modal_oidc", UNSET)

        _tokens = d.pop("tokens", UNSET)
        tokens: list[WorkloadIdentityToken] | Unset = UNSET
        if _tokens is not UNSET:
            tokens = []
            for tokens_item_data in _tokens:
                tokens_item = WorkloadIdentityToken.from_dict(tokens_item_data)

                tokens.append(tokens_item)

        workload_identity_request = cls(
            modal_oidc=modal_oidc,
            tokens=tokens,
        )

        return workload_identity_request
