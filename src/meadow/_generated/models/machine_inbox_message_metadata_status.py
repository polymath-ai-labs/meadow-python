from ..open_enum import OpenStrEnum


class MachineInboxMessageMetadataStatus(OpenStrEnum):
    ACKED = "acked"
    DELIVERED = "delivered"
    EXPIRED = "expired"
    PENDING = "pending"

    def __str__(self) -> str:
        return str(self.value)
