from ..open_enum import OpenStrEnum


class ImageStatus(OpenStrEnum):
    ACTIVE = "active"
    DELETED = "deleted"
    DELETING = "deleting"

    def __str__(self) -> str:
        return str(self.value)
