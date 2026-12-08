from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.provider_account_facts_object import ProviderAccountFactsObject
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.provider_account_balance import ProviderAccountBalance
    from ..models.provider_public_ip_range import ProviderPublicIPRange
    from ..models.provider_region_capabilities import ProviderRegionCapabilities
    from ..models.provider_team_metrics import ProviderTeamMetrics


T = TypeVar("T", bound="ProviderAccountFacts")


@_attrs_define
class ProviderAccountFacts:
    """Read-only account facts returned by `GET /v1/providers/{provider}/account`.

    Attributes:
        object_ (ProviderAccountFactsObject):
        provider (str): The machine provider slug.
        workspace (str | Unset): Provider workspace identifier when applicable (for example, the Blaxel workspace).
        features (list[str] | Unset): Enabled workspace feature keys reported by the provider.
        regions (list[ProviderRegionCapabilities] | Unset): Per-region capability flags and health reported by the
            provider.
        public_ips (list[ProviderPublicIPRange] | Unset): Shared regional public egress CIDR ranges reported by the
            provider.
        team_metrics (ProviderTeamMetrics | Unset):
        balance (ProviderAccountBalance | Unset): The balance the provider reports for the account its stored key
            belongs to (for
            DeepSeek, `GET /user/balance`). `scope` is always `provider_account`: the balance
            is shared by every project and every other user of that provider account, so it
            never shows what one Meadow project spent. Meadow never works out a project's
            charges from changes in it.
    """

    object_: ProviderAccountFactsObject
    provider: str
    workspace: str | Unset = UNSET
    features: list[str] | Unset = UNSET
    regions: list[ProviderRegionCapabilities] | Unset = UNSET
    public_ips: list[ProviderPublicIPRange] | Unset = UNSET
    team_metrics: ProviderTeamMetrics | Unset = UNSET
    balance: ProviderAccountBalance | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        provider = self.provider

        workspace = self.workspace

        features: list[str] | Unset = UNSET
        if not isinstance(self.features, Unset):
            features = self.features

        regions: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.regions, Unset):
            regions = []
            for regions_item_data in self.regions:
                regions_item = regions_item_data.to_dict()
                regions.append(regions_item)

        public_ips: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.public_ips, Unset):
            public_ips = []
            for public_ips_item_data in self.public_ips:
                public_ips_item = public_ips_item_data.to_dict()
                public_ips.append(public_ips_item)

        team_metrics: dict[str, Any] | Unset = UNSET
        if not isinstance(self.team_metrics, Unset):
            team_metrics = self.team_metrics.to_dict()

        balance: dict[str, Any] | Unset = UNSET
        if not isinstance(self.balance, Unset):
            balance = self.balance.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "provider": provider,
            }
        )
        if workspace is not UNSET:
            field_dict["workspace"] = workspace
        if features is not UNSET:
            field_dict["features"] = features
        if regions is not UNSET:
            field_dict["regions"] = regions
        if public_ips is not UNSET:
            field_dict["public_ips"] = public_ips
        if team_metrics is not UNSET:
            field_dict["team_metrics"] = team_metrics
        if balance is not UNSET:
            field_dict["balance"] = balance

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.provider_account_balance import ProviderAccountBalance  # noqa: PLC0415
        from ..models.provider_public_ip_range import ProviderPublicIPRange  # noqa: PLC0415
        from ..models.provider_region_capabilities import ProviderRegionCapabilities  # noqa: PLC0415
        from ..models.provider_team_metrics import ProviderTeamMetrics  # noqa: PLC0415

        d = dict(src_dict)
        object_ = ProviderAccountFactsObject(d.pop("object"))

        provider = d.pop("provider")

        workspace = d.pop("workspace", UNSET)

        features = cast(list[str], d.pop("features", UNSET))

        _regions = d.pop("regions", UNSET)
        regions: list[ProviderRegionCapabilities] | Unset = UNSET
        if _regions is not UNSET:
            regions = []
            for regions_item_data in _regions:
                regions_item = ProviderRegionCapabilities.from_dict(regions_item_data)

                regions.append(regions_item)

        _public_ips = d.pop("public_ips", UNSET)
        public_ips: list[ProviderPublicIPRange] | Unset = UNSET
        if _public_ips is not UNSET:
            public_ips = []
            for public_ips_item_data in _public_ips:
                public_ips_item = ProviderPublicIPRange.from_dict(public_ips_item_data)

                public_ips.append(public_ips_item)

        _team_metrics = d.pop("team_metrics", UNSET)
        team_metrics: ProviderTeamMetrics | Unset
        if isinstance(_team_metrics, Unset):
            team_metrics = UNSET
        else:
            team_metrics = ProviderTeamMetrics.from_dict(_team_metrics)

        _balance = d.pop("balance", UNSET)
        balance: ProviderAccountBalance | Unset
        if isinstance(_balance, Unset):
            balance = UNSET
        else:
            balance = ProviderAccountBalance.from_dict(_balance)

        provider_account_facts = cls(
            object_=object_,
            provider=provider,
            workspace=workspace,
            features=features,
            regions=regions,
            public_ips=public_ips,
            team_metrics=team_metrics,
            balance=balance,
        )

        provider_account_facts.additional_properties = d
        return provider_account_facts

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
