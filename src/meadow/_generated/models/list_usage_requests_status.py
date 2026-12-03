from ..open_enum import OpenStrEnum


class ListUsageRequestsStatus(OpenStrEnum):
    FAILED = "failed"
    SERVED = "served"

    def __str__(self) -> str:
        return str(self.value)
