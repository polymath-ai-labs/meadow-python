from ..open_enum import OpenStrEnum


class KeySpendLimitEventKeyAction(OpenStrEnum):
    NONE = "none"
    PAUSE_MACHINES = "pause_machines"
    STOP_MACHINES = "stop_machines"

    def __str__(self) -> str:
        return str(self.value)
