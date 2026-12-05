from ..open_enum import OpenStrEnum


class KeyToolHold(OpenStrEnum):
    ESTIMATED = "estimated"
    STRICT = "strict"

    def __str__(self) -> str:
        return str(self.value)
