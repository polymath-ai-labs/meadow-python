from enum import StrEnum


class KeyUpdateLimitActionType2Type1(StrEnum):
    STOP_SANDBOXES = "stop_sandboxes"

    def __str__(self) -> str:
        return str(self.value)
