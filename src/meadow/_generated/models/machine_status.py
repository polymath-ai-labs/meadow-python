from ..open_enum import OpenStrEnum


class MachineStatus(OpenStrEnum):
    CREATING = "creating"
    FAILED = "failed"
    PAUSED = "paused"
    QUEUED = "queued"
    RUNNING = "running"
    TERMINATED = "terminated"
    TERMINATING = "terminating"

    def __str__(self) -> str:
        return str(self.value)
