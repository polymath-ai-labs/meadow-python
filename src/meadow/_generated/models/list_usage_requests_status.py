from enum import StrEnum


class ListUsageRequestsStatus(StrEnum):
    FAILED = "failed"
    SERVED = "served"

    def __str__(self) -> str:
        return str(self.value)
