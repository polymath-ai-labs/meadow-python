from ..open_enum import OpenStrEnum


class KeyLimitAction(OpenStrEnum):
    PAUSE_MACHINES = "pause_machines"
    STOP_MACHINES = "stop_machines"

    def __str__(self) -> str:
        return str(self.value)
