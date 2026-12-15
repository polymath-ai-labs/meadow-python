from ..open_enum import OpenStrEnum


class BYOCPairingPollResponseStatus(OpenStrEnum):
    APPROVED = "approved"
    CONSUMED = "consumed"
    DENIED = "denied"
    EXPIRED = "expired"
    PENDING = "pending"

    def __str__(self) -> str:
        return str(self.value)
