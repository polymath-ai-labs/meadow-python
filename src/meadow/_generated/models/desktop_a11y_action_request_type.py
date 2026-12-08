from ..open_enum import OpenStrEnum


class DesktopA11YActionRequestType(OpenStrEnum):
    FOCUS = "focus"
    INVOKE = "invoke"
    SET_VALUE = "set_value"

    def __str__(self) -> str:
        return str(self.value)
