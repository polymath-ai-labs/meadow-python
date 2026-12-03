from ..open_enum import OpenStrEnum


class AccessRequestReceivedStatus(OpenStrEnum):
    RECEIVED = "received"

    def __str__(self) -> str:
        return str(self.value)
