from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.provider_account_balance_scope import ProviderAccountBalanceScope

if TYPE_CHECKING:
    from ..models.provider_balance_amount import ProviderBalanceAmount


T = TypeVar("T", bound="ProviderAccountBalance")


@_attrs_define
class ProviderAccountBalance:
    """The balance the provider reports for the account its stored key belongs to (for
    DeepSeek, `GET /user/balance`). `scope` is always `provider_account`: the balance
    is shared by every project and every other user of that provider account, so it
    never shows what one Meadow project spent. Meadow never works out a project's
    charges from changes in it.

        Attributes:
            scope (ProviderAccountBalanceScope): Always `provider_account`.
            provider_key (str): The name of the stored provider key Meadow read the balance with.
            available (bool): The provider's `is_available`: true when the balance can pay for calls.
            balances (list[ProviderBalanceAmount]): One entry per currency, as the provider reports it.
    """

    scope: ProviderAccountBalanceScope
    provider_key: str
    available: bool
    balances: list[ProviderBalanceAmount]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        scope = self.scope.value

        provider_key = self.provider_key

        available = self.available

        balances = []
        for balances_item_data in self.balances:
            balances_item = balances_item_data.to_dict()
            balances.append(balances_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "scope": scope,
                "provider_key": provider_key,
                "available": available,
                "balances": balances,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.provider_balance_amount import ProviderBalanceAmount  # noqa: PLC0415

        d = dict(src_dict)
        scope = ProviderAccountBalanceScope(d.pop("scope"))

        provider_key = d.pop("provider_key")

        available = d.pop("available")

        balances = []
        _balances = d.pop("balances")
        for balances_item_data in _balances:
            balances_item = ProviderBalanceAmount.from_dict(balances_item_data)

            balances.append(balances_item)

        provider_account_balance = cls(
            scope=scope,
            provider_key=provider_key,
            available=available,
            balances=balances,
        )

        provider_account_balance.additional_properties = d
        return provider_account_balance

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
