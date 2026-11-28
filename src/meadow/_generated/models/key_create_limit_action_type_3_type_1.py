from enum import StrEnum


class KeyCreateLimitActionType3Type1(StrEnum):
    STOP_SANDBOXES = "stop_sandboxes"

    def __str__(self) -> str:
        return str(self.value)
