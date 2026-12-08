from ..open_enum import OpenStrEnum


class GetMachineLogsDirection(OpenStrEnum):
    BACKWARD = "backward"
    FORWARD = "forward"

    def __str__(self) -> str:
        return str(self.value)
