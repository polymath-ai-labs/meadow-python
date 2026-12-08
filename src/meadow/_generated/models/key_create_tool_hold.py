from ..open_enum import OpenStrEnum


class KeyCreateToolHold(OpenStrEnum):
    ESTIMATED = "estimated"
    STRICT = "strict"

    def __str__(self) -> str:
        return str(self.value)
