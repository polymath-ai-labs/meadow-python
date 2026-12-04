from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.sandbox_persistent_storage_state import SandboxPersistentStorageState

T = TypeVar("T", bound="SandboxPersistentStorage")


@_attrs_define
class SandboxPersistentStorage:
    """The kept disk of a persistent macOS sandbox (`persistent` true at create). Left out for any other sandbox.

    Attributes:
        max_storage_days (int): The days the create allowed the disk to be kept.
        storage_expires_at (datetime.datetime): When the disk's allowed time ends.
        auto_delete_on_storage_expiry (bool): Whether Meadow deletes the sandbox and its disk at `storage_expires_at`.
        state (SandboxPersistentStorageState): - `kept`: the disk is kept and the sandbox can start.
            - `storage_expired`: past `storage_expires_at`. The sandbox cannot start;
              the disk is kept and billed until you delete the sandbox.
            - `deleting`: Meadow is deleting the disk and waits for Daytona to confirm.
            - `deleted`: Daytona confirmed the disk is gone.
            - `vendor_copies_may_remain`: Daytona refused or never confirmed the
              delete, so a copy of the disk may remain on the provider.
    """

    max_storage_days: int
    storage_expires_at: datetime.datetime
    auto_delete_on_storage_expiry: bool
    state: SandboxPersistentStorageState
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        max_storage_days = self.max_storage_days

        storage_expires_at = self.storage_expires_at.isoformat()

        auto_delete_on_storage_expiry = self.auto_delete_on_storage_expiry

        state = self.state.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "max_storage_days": max_storage_days,
                "storage_expires_at": storage_expires_at,
                "auto_delete_on_storage_expiry": auto_delete_on_storage_expiry,
                "state": state,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        max_storage_days = d.pop("max_storage_days")

        storage_expires_at = datetime.datetime.fromisoformat(d.pop("storage_expires_at"))

        auto_delete_on_storage_expiry = d.pop("auto_delete_on_storage_expiry")

        state = SandboxPersistentStorageState(d.pop("state"))

        sandbox_persistent_storage = cls(
            max_storage_days=max_storage_days,
            storage_expires_at=storage_expires_at,
            auto_delete_on_storage_expiry=auto_delete_on_storage_expiry,
            state=state,
        )

        sandbox_persistent_storage.additional_properties = d
        return sandbox_persistent_storage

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
