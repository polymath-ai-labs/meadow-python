from ..open_enum import OpenStrEnum


class KeyLimitAction(OpenStrEnum):
    PAUSE_SANDBOXES = "pause_sandboxes"
    STOP_SANDBOXES = "stop_sandboxes"

    def __str__(self) -> str:
        return str(self.value)
