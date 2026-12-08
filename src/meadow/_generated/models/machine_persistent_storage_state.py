from ..open_enum import OpenStrEnum


class MachinePersistentStorageState(OpenStrEnum):
    STORAGE_DELETED = "deleted"
    STORAGE_DELETING = "deleting"
    STORAGE_EXPIRED = "storage_expired"
    STORAGE_KEPT = "kept"
    STORAGE_VENDOR_COPIES_MAY_REMAIN = "vendor_copies_may_remain"

    def __str__(self) -> str:
        return str(self.value)
