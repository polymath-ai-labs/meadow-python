from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.workload_identity_audience_grant import WorkloadIdentityAudienceGrant


T = TypeVar("T", bound="WorkloadIdentityGrants")


@_attrs_define
class WorkloadIdentityGrants:
    """
    Attributes:
        allow_modal_oidc (bool | Unset): Let a create on this Modal key ask for Modal's OIDC token. Only for a `modal`
            key. Default: False.
        audiences (list[WorkloadIdentityAudienceGrant] | Unset): The E2B token audiences a create on this key may ask
            for. Only for an `e2b` key.
    """

    allow_modal_oidc: bool | Unset = False
    audiences: list[WorkloadIdentityAudienceGrant] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        allow_modal_oidc = self.allow_modal_oidc

        audiences: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.audiences, Unset):
            audiences = []
            for audiences_item_data in self.audiences:
                audiences_item = audiences_item_data.to_dict()
                audiences.append(audiences_item)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if allow_modal_oidc is not UNSET:
            field_dict["allow_modal_oidc"] = allow_modal_oidc
        if audiences is not UNSET:
            field_dict["audiences"] = audiences

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.workload_identity_audience_grant import WorkloadIdentityAudienceGrant  # noqa: PLC0415

        d = dict(src_dict)
        allow_modal_oidc = d.pop("allow_modal_oidc", UNSET)

        _audiences = d.pop("audiences", UNSET)
        audiences: list[WorkloadIdentityAudienceGrant] | Unset = UNSET
        if _audiences is not UNSET:
            audiences = []
            for audiences_item_data in _audiences:
                audiences_item = WorkloadIdentityAudienceGrant.from_dict(audiences_item_data)

                audiences.append(audiences_item)

        workload_identity_grants = cls(
            allow_modal_oidc=allow_modal_oidc,
            audiences=audiences,
        )

        return workload_identity_grants
