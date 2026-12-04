from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.image_registration_provider import ImageRegistrationProvider

T = TypeVar("T", bound="ImageRegistration")


@_attrs_define
class ImageRegistration:
    """An image that already exists in your provider account.

    Attributes:
        provider (ImageRegistrationProvider): The provider that holds the image.
        provider_image_ref (str): The provider's name or id for the image: a Daytona snapshot name or id, or a
            Modal image id (`im-...`). Where the `modal-image-names` feature flag is on, a
            Modal image may also be named as `name` or `name:tag` (tag `latest` when left
            out), an image published in the environment of the key's Modal account;
            elsewhere a name returns 403 `feature_disabled`. The provider must report it
            ready. The build returns the provider's id, so a Daytona snapshot name or a
            Modal image name comes back as the id it names at registration.
            A Daytona snapshot made without a Dockerfile serves only its own size: a
            sandbox that asks for another size skips Daytona with an `unsupported`
            attempt.
    """

    provider: ImageRegistrationProvider
    provider_image_ref: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        provider = self.provider.value

        provider_image_ref = self.provider_image_ref

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "provider": provider,
                "provider_image_ref": provider_image_ref,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        provider = ImageRegistrationProvider(d.pop("provider"))

        provider_image_ref = d.pop("provider_image_ref")

        image_registration = cls(
            provider=provider,
            provider_image_ref=provider_image_ref,
        )

        image_registration.additional_properties = d
        return image_registration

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
