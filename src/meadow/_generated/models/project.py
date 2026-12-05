from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.project_write_routing import ProjectWriteRouting
    from ..models.zdr_stored_objects import ZDRStoredObjects


T = TypeVar("T", bound="Project")


@_attrs_define
class Project:
    """
    Attributes:
        name (str): A name for people. Required on create. Must not be empty, and at most 128 characters after trimming.
            It need not be unique.
        id (str): The project id.
        restricted (bool): When true, a `member` or `viewer` sees the project only after `addProjectMember`. Owners,
            admins and keys are not affected.
        created_at (datetime.datetime): When the project was created.
        webhook_url (None | str | Unset): Where to send sandbox events for sandboxes that set no `webhook_url` of their
            own. Must be `https`, and its host must resolve now, only to public addresses. `null` removes it.
        max_sandboxes (int | None | Unset): The most sandboxes of this project that may be alive at once, whichever key
            made them. Null or left out means no cap. It counts the same states as
            `max_sandboxes` on a key, and a create past it returns 403
            `project_sandbox_limit_exceeded`. While a project has a cap, its sandbox
            creates are admitted one at a time, which is a few database statements each.
            It counts sandboxes, not dollars.
        max_always_on_sandboxes (int | Unset): The most always-on sandboxes (`capabilities: ["always_on"]`) of this
            project
            that may be alive at once. 0, the default, allows none: a create asking for
            one returns 403 `project_always_on_limit_exceeded`. Raise it to let the
            project's keys create sandboxes that cost money with no end time. They also
            count toward `max_sandboxes`. Lowering it ends no sandbox.
             Default: 0.
        default_output_cap (int | None | Unset): The output token cap Meadow sends on a model call made with this
            project's
            keys when the call sets none and the key has no `default_output_cap` of its
            own. Null or left out, the default, sends the call unchanged. See
            `default_output_cap` on `POST /v1/keys`.
        max_egress_gb (float | None | Unset): The most data, in GB (10^9 bytes), one sandbox of this project may send
            out
            before Meadow blocks its network or ends it, for a key with no
            `max_egress_gb` of its own or above it. Null or left out, the default, sets no cap. See
            `max_egress_gb` on `POST /v1/keys`.
        routing (ProjectWriteRouting | Unset): Defaults for every request made with this project's keys. On update it is
            replaced as a whole.
        zdr (bool | Unset): True when every model call made with this project's keys is a zero data retention (ZDR)
            call. See `zdr` on `updateProject`.
        allow_external_snapshot_shares (bool | Unset): True when a sandbox create in this project may start from a Boat
            snapshot share code another account made. See `allow_external_snapshot_shares` on `updateProject`.
        allow_direct_signed_file_urls (bool | Unset): True when signed file links may be the provider's own link. See
            `allow_direct_signed_file_urls` on `updateProject`.
        allow_public_ports (bool | Unset): True when a sandbox port in this project may be made public. See
            `allow_public_ports` on `updateProject`.
        webhook_secret (str | Unset): The secret that signs webhook deliveries, starting with `whsec_`. Returned on
            create and when `rotate_webhook_secret` is true. Absent otherwise.
        zdr_stored_objects (ZDRStoredObjects | Unset): How many objects stored at providers Meadow records for a
            project, by type.
            Turning zero data retention on deletes none of them, and they stay at the
            provider until you delete them. Under ZDR you can still list them (files,
            batches, message batches, cached contents), read their records, cancel them and
            delete them, each with the provider key that made it. Each type counts only the
            objects a route can still reach. Objects Meadow never recorded are not counted;
            remove them in the provider's console.
             Example: {'files': 2, 'batches': 1, 'message_batches': 0, 'cached_contents': 1, 'responses': 4, 'interactions':
            0, 'unreachable': 0}.
    """

    name: str
    id: str
    restricted: bool
    created_at: datetime.datetime
    webhook_url: None | str | Unset = UNSET
    max_sandboxes: int | None | Unset = UNSET
    max_always_on_sandboxes: int | Unset = 0
    default_output_cap: int | None | Unset = UNSET
    max_egress_gb: float | None | Unset = UNSET
    routing: ProjectWriteRouting | Unset = UNSET
    zdr: bool | Unset = UNSET
    allow_external_snapshot_shares: bool | Unset = UNSET
    allow_direct_signed_file_urls: bool | Unset = UNSET
    allow_public_ports: bool | Unset = UNSET
    webhook_secret: str | Unset = _attrs_field(default=UNSET, repr=False)
    zdr_stored_objects: ZDRStoredObjects | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        id = self.id

        restricted = self.restricted

        created_at = self.created_at.isoformat()

        webhook_url: None | str | Unset
        if isinstance(self.webhook_url, Unset):
            webhook_url = UNSET
        else:
            webhook_url = self.webhook_url

        max_sandboxes: int | None | Unset
        if isinstance(self.max_sandboxes, Unset):
            max_sandboxes = UNSET
        else:
            max_sandboxes = self.max_sandboxes

        max_always_on_sandboxes = self.max_always_on_sandboxes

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

        zdr = self.zdr

        allow_external_snapshot_shares = self.allow_external_snapshot_shares

        allow_direct_signed_file_urls = self.allow_direct_signed_file_urls

        allow_public_ports = self.allow_public_ports

        webhook_secret = self.webhook_secret

        zdr_stored_objects: dict[str, Any] | Unset = UNSET
        if not isinstance(self.zdr_stored_objects, Unset):
            zdr_stored_objects = self.zdr_stored_objects.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "id": id,
                "restricted": restricted,
                "created_at": created_at,
            }
        )
        if webhook_url is not UNSET:
            field_dict["webhook_url"] = webhook_url
        if max_sandboxes is not UNSET:
            field_dict["max_sandboxes"] = max_sandboxes
        if max_always_on_sandboxes is not UNSET:
            field_dict["max_always_on_sandboxes"] = max_always_on_sandboxes
        if default_output_cap is not UNSET:
            field_dict["default_output_cap"] = default_output_cap
        if max_egress_gb is not UNSET:
            field_dict["max_egress_gb"] = max_egress_gb
        if routing is not UNSET:
            field_dict["routing"] = routing
        if zdr is not UNSET:
            field_dict["zdr"] = zdr
        if allow_external_snapshot_shares is not UNSET:
            field_dict["allow_external_snapshot_shares"] = allow_external_snapshot_shares
        if allow_direct_signed_file_urls is not UNSET:
            field_dict["allow_direct_signed_file_urls"] = allow_direct_signed_file_urls
        if allow_public_ports is not UNSET:
            field_dict["allow_public_ports"] = allow_public_ports
        if webhook_secret is not UNSET:
            field_dict["webhook_secret"] = webhook_secret
        if zdr_stored_objects is not UNSET:
            field_dict["zdr_stored_objects"] = zdr_stored_objects

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.project_write_routing import ProjectWriteRouting  # noqa: PLC0415
        from ..models.zdr_stored_objects import ZDRStoredObjects  # noqa: PLC0415

        d = dict(src_dict)
        name = d.pop("name")

        id = d.pop("id")

        restricted = d.pop("restricted")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        def _parse_webhook_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        webhook_url = _parse_webhook_url(d.pop("webhook_url", UNSET))

        def _parse_max_sandboxes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_sandboxes = _parse_max_sandboxes(d.pop("max_sandboxes", UNSET))

        max_always_on_sandboxes = d.pop("max_always_on_sandboxes", UNSET)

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

        zdr = d.pop("zdr", UNSET)

        allow_external_snapshot_shares = d.pop("allow_external_snapshot_shares", UNSET)

        allow_direct_signed_file_urls = d.pop("allow_direct_signed_file_urls", UNSET)

        allow_public_ports = d.pop("allow_public_ports", UNSET)

        webhook_secret = d.pop("webhook_secret", UNSET)

        _zdr_stored_objects = d.pop("zdr_stored_objects", UNSET)
        zdr_stored_objects: ZDRStoredObjects | Unset
        if isinstance(_zdr_stored_objects, Unset):
            zdr_stored_objects = UNSET
        else:
            zdr_stored_objects = ZDRStoredObjects.from_dict(_zdr_stored_objects)

        project = cls(
            name=name,
            id=id,
            restricted=restricted,
            created_at=created_at,
            webhook_url=webhook_url,
            max_sandboxes=max_sandboxes,
            max_always_on_sandboxes=max_always_on_sandboxes,
            default_output_cap=default_output_cap,
            max_egress_gb=max_egress_gb,
            routing=routing,
            zdr=zdr,
            allow_external_snapshot_shares=allow_external_snapshot_shares,
            allow_direct_signed_file_urls=allow_direct_signed_file_urls,
            allow_public_ports=allow_public_ports,
            webhook_secret=webhook_secret,
            zdr_stored_objects=zdr_stored_objects,
        )

        project.additional_properties = d
        return project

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
