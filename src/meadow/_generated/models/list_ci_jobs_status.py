from ..open_enum import OpenStrEnum


class ListCiJobsStatus(OpenStrEnum):
    CANCELLED = "cancelled"
    COMPLETED = "completed"
    FAILED = "failed"
    PROVISIONING = "provisioning"
    QUEUED = "queued"
    RUNNING = "running"
    WAITING_PICKUP = "waiting_pickup"

    def __str__(self) -> str:
        return str(self.value)
