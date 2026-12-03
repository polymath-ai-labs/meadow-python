from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.project_write_routing_format_conversion import ProjectWriteRoutingFormatConversion
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.project_write_routing_models import ProjectWriteRoutingModels
    from ..models.sandbox_routing import SandboxRouting


T = TypeVar("T", bound="ProjectWriteRouting")


@_attrs_define
class ProjectWriteRouting:
    """Defaults for every request made with this project's keys. On update it is replaced as a whole.

    Attributes:
        models (ProjectWriteRoutingModels | Unset): Defaults for model calls.
        sandboxes (SandboxRouting | Unset): Which sandbox providers may host a sandbox, and in what order. Send it as
            `provider` on `POST /v1/sandboxes`, or store it on a project as
            `routing.sandboxes`. A field set on the request replaces the same field from the
            project. A provider that cannot meet the request (GPU type, lifetime, network
            rule, private registry) is skipped and recorded in `attempts` as `unsupported`.
        lock (bool | Unset): When true, requests cannot override these defaults. A model request that
            sends `provider` or a prefixed model id, a sandbox create that sends
            routing fields in `provider`, and an image create that sends `build_on`
            all return 403. The `x-meadow-format-conversion` header is ignored.
             Default: False.
        format_conversion (ProjectWriteRoutingFormatConversion | Unset): Format conversion for the project's model
            calls. Left out, which is the
            default, a provider that does not speak a call's format may serve it
            through a conversion, except `bedrock`, `vertex` and `azure`. `off` keeps
            every call in its own format. `on` also converts for `bedrock`, `vertex`
            and `azure`, whose converted calls have not been checked live. The
            `x-meadow-format-conversion` header overrides it per call, unless routing
            is locked. A GET leaves it out when it is not set.
    """

    models: ProjectWriteRoutingModels | Unset = UNSET
    sandboxes: SandboxRouting | Unset = UNSET
    lock: bool | Unset = False
    format_conversion: ProjectWriteRoutingFormatConversion | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        models: dict[str, Any] | Unset = UNSET
        if not isinstance(self.models, Unset):
            models = self.models.to_dict()

        sandboxes: dict[str, Any] | Unset = UNSET
        if not isinstance(self.sandboxes, Unset):
            sandboxes = self.sandboxes.to_dict()

        lock = self.lock

        format_conversion: str | Unset = UNSET
        if not isinstance(self.format_conversion, Unset):
            format_conversion = self.format_conversion.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if models is not UNSET:
            field_dict["models"] = models
        if sandboxes is not UNSET:
            field_dict["sandboxes"] = sandboxes
        if lock is not UNSET:
            field_dict["lock"] = lock
        if format_conversion is not UNSET:
            field_dict["format_conversion"] = format_conversion

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.project_write_routing_models import ProjectWriteRoutingModels  # noqa: PLC0415
        from ..models.sandbox_routing import SandboxRouting  # noqa: PLC0415

        d = dict(src_dict)
        _models = d.pop("models", UNSET)
        models: ProjectWriteRoutingModels | Unset
        if isinstance(_models, Unset):
            models = UNSET
        else:
            models = ProjectWriteRoutingModels.from_dict(_models)

        _sandboxes = d.pop("sandboxes", UNSET)
        sandboxes: SandboxRouting | Unset
        if isinstance(_sandboxes, Unset):
            sandboxes = UNSET
        else:
            sandboxes = SandboxRouting.from_dict(_sandboxes)

        lock = d.pop("lock", UNSET)

        _format_conversion = d.pop("format_conversion", UNSET)
        format_conversion: ProjectWriteRoutingFormatConversion | Unset
        if isinstance(_format_conversion, Unset):
            format_conversion = UNSET
        else:
            format_conversion = ProjectWriteRoutingFormatConversion(_format_conversion)

        project_write_routing = cls(
            models=models,
            sandboxes=sandboxes,
            lock=lock,
            format_conversion=format_conversion,
        )

        project_write_routing.additional_properties = d
        return project_write_routing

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
