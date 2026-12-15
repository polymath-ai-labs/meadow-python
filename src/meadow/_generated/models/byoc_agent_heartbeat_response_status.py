from ..open_enum import OpenStrEnum


class BYOCAgentHeartbeatResponseStatus(OpenStrEnum):
    ACTIVE = "active"
    DRAINING = "draining"
    REVOKED = "revoked"

    def __str__(self) -> str:
        return str(self.value)
