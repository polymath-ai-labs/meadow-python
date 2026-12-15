from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AlertDestinations")


@_attrs_define
class AlertDestinations:
    """
    Attributes:
        email_ready (bool): True when a delivering mailer is configured and an eligible admin or owner exists.
        webhook_configured (bool): True when the project has a configured webhook URL.
        budget_email_configured (bool): True when the project budget has one or more email recipients.
    """

    email_ready: bool
    webhook_configured: bool
    budget_email_configured: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        email_ready = self.email_ready

        webhook_configured = self.webhook_configured

        budget_email_configured = self.budget_email_configured

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "email_ready": email_ready,
                "webhook_configured": webhook_configured,
                "budget_email_configured": budget_email_configured,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        email_ready = d.pop("email_ready")

        webhook_configured = d.pop("webhook_configured")

        budget_email_configured = d.pop("budget_email_configured")

        alert_destinations = cls(
            email_ready=email_ready,
            webhook_configured=webhook_configured,
            budget_email_configured=budget_email_configured,
        )

        alert_destinations.additional_properties = d
        return alert_destinations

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
