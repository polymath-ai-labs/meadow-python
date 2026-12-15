from ..open_enum import OpenStrEnum


class BYOCNodeStatus(OpenStrEnum):
    ACTIVE = "active"
    DRAINING = "draining"
    PENDING_PAIR = "pending_pair"
    REVOKED = "revoked"

    def __str__(self) -> str:
        return str(self.value)
