from ..open_enum import OpenStrEnum


class DesktopInputDirection(OpenStrEnum):
    DOWN = "down"
    LEFT = "left"
    RIGHT = "right"
    UP = "up"

    def __str__(self) -> str:
        return str(self.value)
