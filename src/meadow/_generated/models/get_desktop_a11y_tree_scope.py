from ..open_enum import OpenStrEnum


class GetDesktopA11YTreeScope(OpenStrEnum):
    ALL = "all"
    FOCUSED = "focused"
    PID = "pid"

    def __str__(self) -> str:
        return str(self.value)
