from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.alert_category import AlertCategory
from ..models.alert_delivery_state import AlertDeliveryState
from ..models.alert_event_type import AlertEventType
from ..models.alert_stage import AlertStage
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.alert_channels import AlertChannels


T = TypeVar("T", bound="AlertEventPreference")


@_attrs_define
class AlertEventPreference:
    """
    Attributes:
        event_type (AlertEventType): Canonical project alert event type.
        category (AlertCategory): Alert catalog category in display order.
        stage (AlertStage): Release stage of the alert event.
        label (str): Plain display label for the event.
        description (str): Short trigger description for the event.
        defaults (AlertChannels):
        email (bool): Resolved email selection before applying channel masters.
        webhook (bool): Resolved webhook selection before applying channel masters.
        email_state (AlertDeliveryState): Effective delivery state of one channel for one event. Precedence:
            `managed`, `unavailable`, `missing_destination`, `paused`, `off`, `active`.
        webhook_state (AlertDeliveryState): Effective delivery state of one channel for one event. Precedence:
            `managed`, `unavailable`, `missing_destination`, `paused`, `off`, `active`.
        unavailable_reason (None | str | Unset): Reason why an unavailable channel cannot deliver yet, or null when
            delivery is available.
    """

    event_type: AlertEventType
    category: AlertCategory
    stage: AlertStage
    label: str
    description: str
    defaults: AlertChannels
    email: bool
    webhook: bool
    email_state: AlertDeliveryState
    webhook_state: AlertDeliveryState
    unavailable_reason: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        event_type = self.event_type.value

        category = self.category.value

        stage = self.stage.value

        label = self.label

        description = self.description

        defaults = self.defaults.to_dict()

        email = self.email

        webhook = self.webhook

        email_state = self.email_state.value

        webhook_state = self.webhook_state.value

        unavailable_reason: None | str | Unset
        if isinstance(self.unavailable_reason, Unset):
            unavailable_reason = UNSET
        else:
            unavailable_reason = self.unavailable_reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "event_type": event_type,
                "category": category,
                "stage": stage,
                "label": label,
                "description": description,
                "defaults": defaults,
                "email": email,
                "webhook": webhook,
                "email_state": email_state,
                "webhook_state": webhook_state,
            }
        )
        if unavailable_reason is not UNSET:
            field_dict["unavailable_reason"] = unavailable_reason

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.alert_channels import AlertChannels  # noqa: PLC0415

        d = dict(src_dict)
        event_type = AlertEventType(d.pop("event_type"))

        category = AlertCategory(d.pop("category"))

        stage = AlertStage(d.pop("stage"))

        label = d.pop("label")

        description = d.pop("description")

        defaults = AlertChannels.from_dict(d.pop("defaults"))

        email = d.pop("email")

        webhook = d.pop("webhook")

        email_state = AlertDeliveryState(d.pop("email_state"))

        webhook_state = AlertDeliveryState(d.pop("webhook_state"))

        def _parse_unavailable_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unavailable_reason = _parse_unavailable_reason(d.pop("unavailable_reason", UNSET))

        alert_event_preference = cls(
            event_type=event_type,
            category=category,
            stage=stage,
            label=label,
            description=description,
            defaults=defaults,
            email=email,
            webhook=webhook,
            email_state=email_state,
            webhook_state=webhook_state,
            unavailable_reason=unavailable_reason,
        )

        alert_event_preference.additional_properties = d
        return alert_event_preference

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
