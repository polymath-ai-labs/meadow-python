from ..open_enum import OpenStrEnum


class DesktopInputType(OpenStrEnum):
    CLICK = "click"
    DRAG = "drag"
    HOTKEY = "hotkey"
    KEY = "key"
    KEY_DOWN = "key_down"
    KEY_UP = "key_up"
    MOUSE_DOWN = "mouse_down"
    MOUSE_MOVE = "mouse_move"
    MOUSE_UP = "mouse_up"
    SCROLL = "scroll"
    TEXT = "text"

    def __str__(self) -> str:
        return str(self.value)
