from ..open_enum import OpenStrEnum


class CIJobCleanupState(OpenStrEnum):
    CONFIRMED = "confirmed"
    NONE = "none"
    PENDING = "pending"

    def __str__(self) -> str:
        return str(self.value)
