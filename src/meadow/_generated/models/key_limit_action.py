from ..open_enum import OpenStrEnum


class KeyLimitAction(OpenStrEnum):
    STOP_SANDBOXES = "stop_sandboxes"

    def __str__(self) -> str:
        return str(self.value)
