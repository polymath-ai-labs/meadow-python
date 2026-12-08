from ..open_enum import OpenStrEnum


class MachineSidecarState(OpenStrEnum):
    NOT_STARTED = "not_started"
    RUNNING = "running"
    TERMINATED = "terminated"

    def __str__(self) -> str:
        return str(self.value)
