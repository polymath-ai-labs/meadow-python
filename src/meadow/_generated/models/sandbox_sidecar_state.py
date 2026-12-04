from ..open_enum import OpenStrEnum


class SandboxSidecarState(OpenStrEnum):
    NOT_STARTED = "not_started"
    RUNNING = "running"
    TERMINATED = "terminated"

    def __str__(self) -> str:
        return str(self.value)
