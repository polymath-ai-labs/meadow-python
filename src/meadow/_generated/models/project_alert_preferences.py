from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.project_alert_preferences_object import ProjectAlertPreferencesObject

if TYPE_CHECKING:
    from ..models.alert_channels import AlertChannels
    from ..models.alert_destinations import AlertDestinations
    from ..models.alert_event_preference import AlertEventPreference


T = TypeVar("T", bound="ProjectAlertPreferences")


@_attrs_define
class ProjectAlertPreferences:
    """
    Attributes:
        object_ (ProjectAlertPreferencesObject):
        project_id (str): The project id.
        revision (str): Opaque revision token combining settings version and catalog version.
        updated_at (datetime.datetime | None): When settings were last saved, or null when using defaults.
        can_edit (bool): True when the caller is allowed to update alert preferences for this project.
        channels (AlertChannels):
        destinations (AlertDestinations):
        events (list[AlertEventPreference]): All 40 alert events in canonical catalog order.
    """

    object_: ProjectAlertPreferencesObject
    project_id: str
    revision: str
    updated_at: datetime.datetime | None
    can_edit: bool
    channels: AlertChannels
    destinations: AlertDestinations
    events: list[AlertEventPreference]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        project_id = self.project_id

        revision = self.revision

        updated_at: None | str
        if isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at

        can_edit = self.can_edit

        channels = self.channels.to_dict()

        destinations = self.destinations.to_dict()

        events = []
        for events_item_data in self.events:
            events_item = events_item_data.to_dict()
            events.append(events_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "project_id": project_id,
                "revision": revision,
                "updated_at": updated_at,
                "can_edit": can_edit,
                "channels": channels,
                "destinations": destinations,
                "events": events,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.alert_channels import AlertChannels  # noqa: PLC0415
        from ..models.alert_destinations import AlertDestinations  # noqa: PLC0415
        from ..models.alert_event_preference import AlertEventPreference  # noqa: PLC0415

        d = dict(src_dict)
        object_ = ProjectAlertPreferencesObject(d.pop("object"))

        project_id = d.pop("project_id")

        revision = d.pop("revision")

        def _parse_updated_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = datetime.datetime.fromisoformat(data)

                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        updated_at = _parse_updated_at(d.pop("updated_at"))

        can_edit = d.pop("can_edit")

        channels = AlertChannels.from_dict(d.pop("channels"))

        destinations = AlertDestinations.from_dict(d.pop("destinations"))

        events = []
        _events = d.pop("events")
        for events_item_data in _events:
            events_item = AlertEventPreference.from_dict(events_item_data)

            events.append(events_item)

        project_alert_preferences = cls(
            object_=object_,
            project_id=project_id,
            revision=revision,
            updated_at=updated_at,
            can_edit=can_edit,
            channels=channels,
            destinations=destinations,
            events=events,
        )

        project_alert_preferences.additional_properties = d
        return project_alert_preferences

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
