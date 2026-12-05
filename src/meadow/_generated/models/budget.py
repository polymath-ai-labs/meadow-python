from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.budget_object import BudgetObject
from ..models.budget_scope import BudgetScope
from ..models.budget_write_reset_interval import BudgetWriteResetInterval
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.budget_notification_channel import BudgetNotificationChannel


T = TypeVar("T", bound="Budget")


@_attrs_define
class Budget:
    """
    Attributes:
        limit_usd (float): The amount to watch in one window, in US dollars. The name is the one on OpenRouter budgets.
            A plain JSON number above 0 and below 10^12 with at most 12 decimal places, read as written.
        reset_interval (BudgetWriteResetInterval): The window. `daily` starts at midnight UTC, `weekly` on Monday at
            midnight UTC, `monthly` on the first of the month at midnight UTC: the clock of `limit_reset` on keys.
        id (str): The budget id (`bud_...`).
        object_ (BudgetObject): Always `budget`.
        scope (BudgetScope): Whether the budget covers the whole account or one project.
        spend_usd (float): What was spent in the current window, from the usage records: model calls at list price, and
            sandboxes that ended in the window with a cost the provider reported, plus their `egress_cost`. A running
            sandbox adds nothing until it ends and the provider reports it. The name is OpenRouter's.
        remaining_usd (float): `limit_usd` minus `spend_usd`. It can be negative: an alert-only budget does not stop
            spend, and one call may end above a hard limit.
        resets_at (datetime.datetime): When the current window ends.
        unknown_cost_records (int): Records in the window with no cost: calls on a provider Meadow has no price for,
            calls with estimated tokens, sandboxes with no price. When this is above 0, `spend_usd` is lower than what you
            were billed.
        created_at (datetime.datetime): When the budget was first set.
        updated_at (datetime.datetime): When it was last replaced.
        hard_limit (bool | Unset): False, the default: the budget only alerts and never refuses a call. True
            makes `limit_usd` a ceiling for the window. The dollars counted are model
            spend as it happens, at list price, and sandbox spend: a sandbox create
            holds the most the sandbox can cost, and when it ends it is charged the
            provider's figure, or its list rate times the seconds it ran until the
            provider reports one. Once they reach it, model calls and sandbox creates
            in its scope are refused with 402 `budget_exceeded`, and a call or a
            sandbox whose held estimate does not fit what is left is refused the same
            way. A key in the scope of a hard budget is
            held to the rules of a key with a dollar `limit`: a model call must send an
            output cap, and a route that includes a provider with no price is refused
            with 403 `key_spend_price_unknown`.

            When it is switched on, the count starts at the window's `spend_usd` so
            far. A hard limit never stops a running sandbox: sandboxes that are running
            keep running, and their cost counts only after they end. Left out of a `PUT`, it is
            false: a `PUT` replaces the whole budget.
             Default: False.
        alert_thresholds (list[int] | Unset): Percentages of `limit_usd` that send an alert when spend first reaches
            them. Whole numbers from 1 to 100, no repeats. Left out, `[50, 75, 100]`. An empty list sends no alerts.
        notification_channel (BudgetNotificationChannel | None | Unset): Where alert emails go, shaped as on OpenAI
            spend alerts. Null or left out sends no email. Webhook events are sent either way.
        project_id (None | str | Unset): The project, for a project budget. Null for the account budget.
        enforced_spend_usd (float | None | Unset): The dollars counted against a budget with `hard_limit` in the current
            window: the number the 402 is decided on. Null when `hard_limit` is false. It can be above `spend_usd`: a call
            whose cost could not be measured is counted at the estimate that was held for it, and the usage records arrive a
            little later than the count.
    """

    limit_usd: float
    reset_interval: BudgetWriteResetInterval
    id: str
    object_: BudgetObject
    scope: BudgetScope
    spend_usd: float
    remaining_usd: float
    resets_at: datetime.datetime
    unknown_cost_records: int
    created_at: datetime.datetime
    updated_at: datetime.datetime
    hard_limit: bool | Unset = False
    alert_thresholds: list[int] | Unset = UNSET
    notification_channel: BudgetNotificationChannel | None | Unset = UNSET
    project_id: None | str | Unset = UNSET
    enforced_spend_usd: float | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        from ..models.budget_notification_channel import BudgetNotificationChannel  # noqa: PLC0415

        limit_usd = self.limit_usd

        reset_interval = self.reset_interval.value

        id = self.id

        object_ = self.object_.value

        scope = self.scope.value

        spend_usd = self.spend_usd

        remaining_usd = self.remaining_usd

        resets_at = self.resets_at.isoformat()

        unknown_cost_records = self.unknown_cost_records

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        hard_limit = self.hard_limit

        alert_thresholds: list[int] | Unset = UNSET
        if not isinstance(self.alert_thresholds, Unset):
            alert_thresholds = self.alert_thresholds

        notification_channel: dict[str, Any] | None | Unset
        if isinstance(self.notification_channel, Unset):
            notification_channel = UNSET
        elif isinstance(self.notification_channel, BudgetNotificationChannel):
            notification_channel = self.notification_channel.to_dict()
        else:
            notification_channel = self.notification_channel

        project_id: None | str | Unset
        if isinstance(self.project_id, Unset):
            project_id = UNSET
        else:
            project_id = self.project_id

        enforced_spend_usd: float | None | Unset
        if isinstance(self.enforced_spend_usd, Unset):
            enforced_spend_usd = UNSET
        else:
            enforced_spend_usd = self.enforced_spend_usd

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "limit_usd": limit_usd,
                "reset_interval": reset_interval,
                "id": id,
                "object": object_,
                "scope": scope,
                "spend_usd": spend_usd,
                "remaining_usd": remaining_usd,
                "resets_at": resets_at,
                "unknown_cost_records": unknown_cost_records,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if hard_limit is not UNSET:
            field_dict["hard_limit"] = hard_limit
        if alert_thresholds is not UNSET:
            field_dict["alert_thresholds"] = alert_thresholds
        if notification_channel is not UNSET:
            field_dict["notification_channel"] = notification_channel
        if project_id is not UNSET:
            field_dict["project_id"] = project_id
        if enforced_spend_usd is not UNSET:
            field_dict["enforced_spend_usd"] = enforced_spend_usd

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.budget_notification_channel import BudgetNotificationChannel  # noqa: PLC0415

        d = dict(src_dict)
        limit_usd = d.pop("limit_usd")

        reset_interval = BudgetWriteResetInterval(d.pop("reset_interval"))

        id = d.pop("id")

        object_ = BudgetObject(d.pop("object"))

        scope = BudgetScope(d.pop("scope"))

        spend_usd = d.pop("spend_usd")

        remaining_usd = d.pop("remaining_usd")

        resets_at = datetime.datetime.fromisoformat(d.pop("resets_at"))

        unknown_cost_records = d.pop("unknown_cost_records")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        hard_limit = d.pop("hard_limit", UNSET)

        alert_thresholds = cast(list[int], d.pop("alert_thresholds", UNSET))

        def _parse_notification_channel(data: object) -> BudgetNotificationChannel | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                notification_channel_type_0 = BudgetNotificationChannel.from_dict(data)

                return notification_channel_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BudgetNotificationChannel | None | Unset, data)

        notification_channel = _parse_notification_channel(d.pop("notification_channel", UNSET))

        def _parse_project_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        project_id = _parse_project_id(d.pop("project_id", UNSET))

        def _parse_enforced_spend_usd(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        enforced_spend_usd = _parse_enforced_spend_usd(d.pop("enforced_spend_usd", UNSET))

        budget = cls(
            limit_usd=limit_usd,
            reset_interval=reset_interval,
            id=id,
            object_=object_,
            scope=scope,
            spend_usd=spend_usd,
            remaining_usd=remaining_usd,
            resets_at=resets_at,
            unknown_cost_records=unknown_cost_records,
            created_at=created_at,
            updated_at=updated_at,
            hard_limit=hard_limit,
            alert_thresholds=alert_thresholds,
            notification_channel=notification_channel,
            project_id=project_id,
            enforced_spend_usd=enforced_spend_usd,
        )

        budget.additional_properties = d
        return budget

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
