from ..open_enum import OpenStrEnum


class KeyUpdateToolHold(OpenStrEnum):
    ESTIMATED = "estimated"
    STRICT = "strict"

    def __str__(self) -> str:
        return str(self.value)
