from enum import StrEnum


class SandboxStatus(StrEnum):
    CREATING = "creating"
    FAILED = "failed"
    RUNNING = "running"
    TERMINATED = "terminated"
    TERMINATING = "terminating"

    def __str__(self) -> str:
        return str(self.value)
