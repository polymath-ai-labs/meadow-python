from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.project_write_routing import ProjectWriteRouting


T = TypeVar("T", bound="ProjectCreate")


@_attrs_define
class ProjectCreate:
    """The body of `createProject`. `name` is required here. On `updateProject` every field is optional.

    Attributes:
        name (str): A name for people. Required on create. Must not be empty, and at most 128 characters after trimming.
            It need not be unique.
        webhook_url (None | str | Unset): Where to send machine events for machines that set no `webhook_url` of their
            own. Must be `https`, and its host must resolve now, only to public addresses. `null` removes it.
        max_machines (int | None | Unset): The most machines of this project that may be alive at once, whichever key
            made them. Null or left out means no cap. It counts the same states as
            `max_machines` on a key, and a create past it returns 403
            `project_machine_limit_exceeded`. While a project has a cap, its machine
            creates are admitted one at a time, which is a few database statements each.
            It counts machines, not dollars.
        max_always_on_machines (int | Unset): The most always-on machines (`capabilities: ["always_on"]`) of this
            project
            that may be alive at once. 0, the default, allows none: a create asking for
            one returns 403 `project_always_on_limit_exceeded`. Raise it to let the
            project's keys create machines that cost money with no end time. They also
            count toward `max_machines`. Lowering it ends no machine.
             Default: 0.
        default_output_cap (int | None | Unset): The output token cap Meadow sends on a model call made with this
            project's
            keys when the call sets none and the key has no `default_output_cap` of its
            own. Null or left out, the default, sends the call unchanged. See
            `default_output_cap` on `POST /v1/keys`.
        max_egress_gb (float | None | Unset): The most data, in GB (10^9 bytes), one machine of this project may send
            out
            before Meadow blocks its network or ends it, for a key with no
            `max_egress_gb` of its own or above it. Null or left out, the default, sets no cap. See
            `max_egress_gb` on `POST /v1/keys`.
        routing (ProjectWriteRouting | Unset): Defaults for every request made with this project's keys. On update it is
            replaced as a whole.
    """

    name: str
    webhook_url: None | str | Unset = UNSET
    max_machines: int | None | Unset = UNSET
    max_always_on_machines: int | Unset = 0
    default_output_cap: int | None | Unset = UNSET
    max_egress_gb: float | None | Unset = UNSET
    routing: ProjectWriteRouting | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        webhook_url: None | str | Unset
        if isinstance(self.webhook_url, Unset):
            webhook_url = UNSET
        else:
            webhook_url = self.webhook_url

        max_machines: int | None | Unset
        if isinstance(self.max_machines, Unset):
            max_machines = UNSET
        else:
            max_machines = self.max_machines

        max_always_on_machines = self.max_always_on_machines

        default_output_cap: int | None | Unset
        if isinstance(self.default_output_cap, Unset):
            default_output_cap = UNSET
        else:
            default_output_cap = self.default_output_cap

        max_egress_gb: float | None | Unset
        if isinstance(self.max_egress_gb, Unset):
            max_egress_gb = UNSET
        else:
            max_egress_gb = self.max_egress_gb

        routing: dict[str, Any] | Unset = UNSET
        if not isinstance(self.routing, Unset):
            routing = self.routing.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
            }
        )
        if webhook_url is not UNSET:
            field_dict["webhook_url"] = webhook_url
        if max_machines is not UNSET:
            field_dict["max_machines"] = max_machines
        if max_always_on_machines is not UNSET:
            field_dict["max_always_on_machines"] = max_always_on_machines
        if default_output_cap is not UNSET:
            field_dict["default_output_cap"] = default_output_cap
        if max_egress_gb is not UNSET:
            field_dict["max_egress_gb"] = max_egress_gb
        if routing is not UNSET:
            field_dict["routing"] = routing

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.project_write_routing import ProjectWriteRouting  # noqa: PLC0415

        d = dict(src_dict)
        name = d.pop("name")

        def _parse_webhook_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        webhook_url = _parse_webhook_url(d.pop("webhook_url", UNSET))

        def _parse_max_machines(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_machines = _parse_max_machines(d.pop("max_machines", UNSET))

        max_always_on_machines = d.pop("max_always_on_machines", UNSET)

        def _parse_default_output_cap(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        default_output_cap = _parse_default_output_cap(d.pop("default_output_cap", UNSET))

        def _parse_max_egress_gb(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        max_egress_gb = _parse_max_egress_gb(d.pop("max_egress_gb", UNSET))

        _routing = d.pop("routing", UNSET)
        routing: ProjectWriteRouting | Unset
        if isinstance(_routing, Unset):
            routing = UNSET
        else:
            routing = ProjectWriteRouting.from_dict(_routing)

        project_create = cls(
            name=name,
            webhook_url=webhook_url,
            max_machines=max_machines,
            max_always_on_machines=max_always_on_machines,
            default_output_cap=default_output_cap,
            max_egress_gb=max_egress_gb,
            routing=routing,
        )

        project_create.additional_properties = d
        return project_create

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
