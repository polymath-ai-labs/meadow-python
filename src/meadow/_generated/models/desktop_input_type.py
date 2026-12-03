from ..open_enum import OpenStrEnum


class DesktopInputType(OpenStrEnum):
    CLICK = "click"
    DRAG = "drag"
    KEY = "key"
    SCROLL = "scroll"
    TEXT = "text"

    def __str__(self) -> str:
        return str(self.value)
