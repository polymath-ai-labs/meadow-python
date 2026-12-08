from ..open_enum import OpenStrEnum


class DesktopInputButton(OpenStrEnum):
    LEFT = "left"
    MIDDLE = "middle"
    RIGHT = "right"

    def __str__(self) -> str:
        return str(self.value)
