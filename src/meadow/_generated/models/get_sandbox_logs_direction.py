from ..open_enum import OpenStrEnum


class GetSandboxLogsDirection(OpenStrEnum):
    BACKWARD = "backward"
    FORWARD = "forward"

    def __str__(self) -> str:
        return str(self.value)
