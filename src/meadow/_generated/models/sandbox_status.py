from ..open_enum import OpenStrEnum


class SandboxStatus(OpenStrEnum):
    CREATING = "creating"
    FAILED = "failed"
    PAUSED = "paused"
    RUNNING = "running"
    TERMINATED = "terminated"
    TERMINATING = "terminating"

    def __str__(self) -> str:
        return str(self.value)
