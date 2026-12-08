from ..open_enum import OpenStrEnum


class DesktopActionsResultObject(OpenStrEnum):
    DESKTOP_ACTIONS = "desktop_actions"

    def __str__(self) -> str:
        return str(self.value)
