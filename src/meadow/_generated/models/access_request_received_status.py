from enum import StrEnum


class AccessRequestReceivedStatus(StrEnum):
    RECEIVED = "received"

    def __str__(self) -> str:
        return str(self.value)
