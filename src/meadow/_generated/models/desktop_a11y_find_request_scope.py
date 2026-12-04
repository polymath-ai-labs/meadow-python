from ..open_enum import OpenStrEnum


class DesktopA11YFindRequestScope(OpenStrEnum):
    ALL = "all"
    FOCUSED = "focused"
    PID = "pid"

    def __str__(self) -> str:
        return str(self.value)
