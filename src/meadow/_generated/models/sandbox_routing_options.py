from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.sandbox_routing_options_additional_property import SandboxRoutingOptionsAdditionalProperty


T = TypeVar("T", bound="SandboxRoutingOptions")


@_attrs_define
class SandboxRoutingOptions:
    """Vendor-specific settings, keyed by provider, for example
    `{"daytona": {"spot": true}}`. This is the only place vendor-specific
    settings appear. A provider's entry is ignored when another provider serves
    the request. On a request, the options for a provider replace the project's
    options for that provider.

    Meadow accepts a fixed set of keys for each provider and checks their types:

    - `daytona`: `spot`, `public`, `ephemeral`, `kvm` (booleans), `target`, `user`
      (strings), `language` (`python`, `javascript`, or `typescript`).
    - `modal`: `cloud` (string), `regions` (array of strings), `runtime` (`gvisor`
      or `vm`), `burst` (boolean). With `burst` true, `resources.cpu` and
      `resources.memory_mb` are only reserved and the sandbox may use more, as
      Modal's own default does. Left out or false, they are hard limits.

    Any other key returns 400, whichever provider would have served the request.
    The same check runs when a project is created or patched with
    `routing.sandboxes.options`, and that 400 names the project field. A setting
    that Meadow controls itself, such as the name, image, timeouts, or network
    rules, cannot be set here.

    """

    additional_properties: dict[str, SandboxRoutingOptionsAdditionalProperty] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            field_dict[prop_name] = prop.to_dict()

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.sandbox_routing_options_additional_property import SandboxRoutingOptionsAdditionalProperty  # noqa: PLC0415

        d = dict(src_dict)
        sandbox_routing_options = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional_property = SandboxRoutingOptionsAdditionalProperty.from_dict(prop_dict)

            additional_properties[prop_name] = additional_property

        sandbox_routing_options.additional_properties = additional_properties
        return sandbox_routing_options

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> SandboxRoutingOptionsAdditionalProperty:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: SandboxRoutingOptionsAdditionalProperty) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
