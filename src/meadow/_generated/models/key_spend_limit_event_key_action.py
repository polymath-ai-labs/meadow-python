from ..open_enum import OpenStrEnum


class KeySpendLimitEventKeyAction(OpenStrEnum):
    NONE = "none"
    PAUSE_SANDBOXES = "pause_sandboxes"
    STOP_SANDBOXES = "stop_sandboxes"

    def __str__(self) -> str:
        return str(self.value)
