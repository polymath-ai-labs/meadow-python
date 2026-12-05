from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.project_write_routing import ProjectWriteRouting


T = TypeVar("T", bound="ProjectUpdate")


@_attrs_define
class ProjectUpdate:
    """
    Attributes:
        name (str | Unset): A name for people. Required on create. Must not be empty, and at most 128 characters after
            trimming. It need not be unique.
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
        rotate_webhook_secret (bool | Unset): When true, replace the webhook secret. The new secret is returned once in
            `webhook_secret`. The previous secret stays valid for 24 hours, and so does every
            earlier secret still inside its own 24 hours. The rotation and the other
            fields of the same request are applied together or not at all.
        restricted (bool | Unset): When true, only owners, admins and the people added with `addProjectMember` see the
            project.
        zdr (bool | Unset): Zero data retention (ZDR) for every model call made with this project's keys.
            Meadow keeps no request or response content; it keeps the metadata listed in
            the data retention guide. Your provider's retention is set by your account
            with that provider. A ZDR call goes only to a provider key that is eligible
            under ZDR, and answers 422 `no_provider_meets_zdr` when none is. An owner, or a
            key with the `admin` scope, may turn it on; only an owner, signed in, may turn
            it off, and never while the calling key is under ZDR (403 `role_not_allowed` or
            `zdr_change_refused`). Each change is in the audit log with the value before and
            after. While the
            `zero-data-retention` feature is off for the account, sending it returns 403
            `feature_disabled`. Turning it on deletes nothing: the answer's
            `zdr_stored_objects` counts the objects stored at providers that Meadow
            records for the project, which you can still delete under ZDR.
        allow_external_snapshot_shares (bool | Unset): When true, a sandbox create in this project may start from a Boat
            snapshot
            share code (`provider.options.boat.share_code`) that another Boat account
            made. False, the default, refuses such a create with 403
            `external_snapshot_share_not_allowed`. A share code starts a disk Meadow has
            not seen, made by an account that is not yours. Needs the `admin` scope.
            While the `sandbox-native-extras-v2` feature is off for the account, sending
            it returns 403 `feature_disabled`. Each change is in the project's audit entry.
        allow_direct_signed_file_urls (bool | Unset): When true, `POST /v1/sandboxes/{sandbox_id}/files/sign` may return
            the
            provider's own signed link when asked with `direct: true`. A direct link
            keeps working after the Meadow key that asked for it is revoked, until it
            expires (at most 300 seconds). False by default. Needs an owner or admin,
            or a key with the `admin` scope. While the `sandbox-signed-file-urls`
            feature is off for the project, sending it returns 403 `feature_disabled`.
        allow_public_ports (bool | Unset): When true, a sandbox port in this project may be made public with
            `POST /v1/sandboxes/{sandbox_id}/ports/{port}` and `public: true`. False, the
            default, keeps every port private. Each change is in the audit log with the
            value before. Turning it off does not close ports that are already public:
            call `DELETE` on the port. While the `sandbox-public-ports` feature is off for
            the account or project, sending it returns 403 `feature_disabled`.
    """

    name: str | Unset = UNSET
    webhook_url: None | str | Unset = UNSET
    max_sandboxes: int | None | Unset = UNSET
    max_always_on_sandboxes: int | Unset = 0
    default_output_cap: int | None | Unset = UNSET
    max_egress_gb: float | None | Unset = UNSET
    routing: ProjectWriteRouting | Unset = UNSET
    rotate_webhook_secret: bool | Unset = UNSET
    restricted: bool | Unset = UNSET
    zdr: bool | Unset = UNSET
    allow_external_snapshot_shares: bool | Unset = UNSET
    allow_direct_signed_file_urls: bool | Unset = UNSET
    allow_public_ports: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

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

        rotate_webhook_secret = self.rotate_webhook_secret

        restricted = self.restricted

        zdr = self.zdr

        allow_external_snapshot_shares = self.allow_external_snapshot_shares

        allow_direct_signed_file_urls = self.allow_direct_signed_file_urls

        allow_public_ports = self.allow_public_ports

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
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
        if rotate_webhook_secret is not UNSET:
            field_dict["rotate_webhook_secret"] = rotate_webhook_secret
        if restricted is not UNSET:
            field_dict["restricted"] = restricted
        if zdr is not UNSET:
            field_dict["zdr"] = zdr
        if allow_external_snapshot_shares is not UNSET:
            field_dict["allow_external_snapshot_shares"] = allow_external_snapshot_shares
        if allow_direct_signed_file_urls is not UNSET:
            field_dict["allow_direct_signed_file_urls"] = allow_direct_signed_file_urls
        if allow_public_ports is not UNSET:
            field_dict["allow_public_ports"] = allow_public_ports

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.project_write_routing import ProjectWriteRouting  # noqa: PLC0415

        d = dict(src_dict)
        name = d.pop("name", UNSET)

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

        rotate_webhook_secret = d.pop("rotate_webhook_secret", UNSET)

        restricted = d.pop("restricted", UNSET)

        zdr = d.pop("zdr", UNSET)

        allow_external_snapshot_shares = d.pop("allow_external_snapshot_shares", UNSET)

        allow_direct_signed_file_urls = d.pop("allow_direct_signed_file_urls", UNSET)

        allow_public_ports = d.pop("allow_public_ports", UNSET)

        project_update = cls(
            name=name,
            webhook_url=webhook_url,
            max_sandboxes=max_sandboxes,
            max_always_on_sandboxes=max_always_on_sandboxes,
            default_output_cap=default_output_cap,
            max_egress_gb=max_egress_gb,
            routing=routing,
            rotate_webhook_secret=rotate_webhook_secret,
            restricted=restricted,
            zdr=zdr,
            allow_external_snapshot_shares=allow_external_snapshot_shares,
            allow_direct_signed_file_urls=allow_direct_signed_file_urls,
            allow_public_ports=allow_public_ports,
        )

        project_update.additional_properties = d
        return project_update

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
