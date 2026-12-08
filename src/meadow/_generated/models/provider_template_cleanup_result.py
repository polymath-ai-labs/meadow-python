from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.provider_template_cleanup_result_object import ProviderTemplateCleanupResultObject

if TYPE_CHECKING:
    from ..models.provider_template_cleanup_failure import ProviderTemplateCleanupFailure


T = TypeVar("T", bound="ProviderTemplateCleanupResult")


@_attrs_define
class ProviderTemplateCleanupResult:
    """
    Attributes:
        object_ (ProviderTemplateCleanupResultObject):
        provider (str):
        deleted (list[str]):
        skipped (list[str]):
        failed (list[ProviderTemplateCleanupFailure]):
    """

    object_: ProviderTemplateCleanupResultObject
    provider: str
    deleted: list[str]
    skipped: list[str]
    failed: list[ProviderTemplateCleanupFailure]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        provider = self.provider

        deleted = self.deleted

        skipped = self.skipped

        failed = []
        for failed_item_data in self.failed:
            failed_item = failed_item_data.to_dict()
            failed.append(failed_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "provider": provider,
                "deleted": deleted,
                "skipped": skipped,
                "failed": failed,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.provider_template_cleanup_failure import ProviderTemplateCleanupFailure  # noqa: PLC0415

        d = dict(src_dict)
        object_ = ProviderTemplateCleanupResultObject(d.pop("object"))

        provider = d.pop("provider")

        deleted = cast(list[str], d.pop("deleted"))

        skipped = cast(list[str], d.pop("skipped"))

        failed = []
        _failed = d.pop("failed")
        for failed_item_data in _failed:
            failed_item = ProviderTemplateCleanupFailure.from_dict(failed_item_data)

            failed.append(failed_item)

        provider_template_cleanup_result = cls(
            object_=object_,
            provider=provider,
            deleted=deleted,
            skipped=skipped,
            failed=failed,
        )

        provider_template_cleanup_result.additional_properties = d
        return provider_template_cleanup_result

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
