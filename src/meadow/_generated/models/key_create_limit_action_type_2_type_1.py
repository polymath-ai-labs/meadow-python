from enum import StrEnum


class KeyCreateLimitActionType2Type1(StrEnum):
    STOP_SANDBOXES = "stop_sandboxes"

    def __str__(self) -> str:
        return str(self.value)
