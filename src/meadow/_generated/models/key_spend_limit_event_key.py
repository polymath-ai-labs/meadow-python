from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.key_spend_limit_event_key_action import KeySpendLimitEventKeyAction

T = TypeVar("T", bound="KeySpendLimitEventKey")


@_attrs_define
class KeySpendLimitEventKey:
    """
    Attributes:
        id (str): The API key id (`key_...`).
        name (None | str): The key name, or null when unnamed.
        project_id (str): The project the key belongs to.
        limit (float): The key dollar limit in US dollars.
        usage (float): The key dollar usage in the current period in US dollars.
        period_start (datetime.datetime): Start of the limit period in UTC (the `limit_reset` boundary, or the key
            creation time when `limit_reset` is null).
        action (KeySpendLimitEventKeyAction): The action configured on the key (`stop_sandboxes`, `pause_sandboxes`, or
            `none` when `limit_action` is null).
    """

    id: str
    name: None | str
    project_id: str
    limit: float
    usage: float
    period_start: datetime.datetime
    action: KeySpendLimitEventKeyAction
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name: None | str
        name = self.name

        project_id = self.project_id

        limit = self.limit

        usage = self.usage

        period_start = self.period_start.isoformat()

        action = self.action.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "project_id": project_id,
                "limit": limit,
                "usage": usage,
                "period_start": period_start,
                "action": action,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))

        project_id = d.pop("project_id")

        limit = d.pop("limit")

        usage = d.pop("usage")

        period_start = datetime.datetime.fromisoformat(d.pop("period_start"))

        action = KeySpendLimitEventKeyAction(d.pop("action"))

        key_spend_limit_event_key = cls(
            id=id,
            name=name,
            project_id=project_id,
            limit=limit,
            usage=usage,
            period_start=period_start,
            action=action,
        )

        key_spend_limit_event_key.additional_properties = d
        return key_spend_limit_event_key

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
