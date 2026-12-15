from ..open_enum import OpenStrEnum


class MachineAgentLoginState(OpenStrEnum):
    AWAITING_BROWSER = "awaiting_browser"
    CANCELLED = "cancelled"
    CONNECTED = "connected"
    EXPIRED = "expired"
    FAILED = "failed"
    PENDING = "pending"

    def __str__(self) -> str:
        return str(self.value)
