from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.provider_webhook_delivery_object import ProviderWebhookDeliveryObject
from ..models.provider_webhook_delivery_outcome import ProviderWebhookDeliveryOutcome

T = TypeVar("T", bound="ProviderWebhookDelivery")


@_attrs_define
class ProviderWebhookDelivery:
    """What Meadow did with one signed lifecycle event.

    Attributes:
        object_ (ProviderWebhookDeliveryObject): Always `provider_webhook_delivery`.
        outcome (ProviderWebhookDeliveryOutcome): See the route's description.
    """

    object_: ProviderWebhookDeliveryObject
    outcome: ProviderWebhookDeliveryOutcome
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        outcome = self.outcome.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "outcome": outcome,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        object_ = ProviderWebhookDeliveryObject(d.pop("object"))

        outcome = ProviderWebhookDeliveryOutcome(d.pop("outcome"))

        provider_webhook_delivery = cls(
            object_=object_,
            outcome=outcome,
        )

        provider_webhook_delivery.additional_properties = d
        return provider_webhook_delivery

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
