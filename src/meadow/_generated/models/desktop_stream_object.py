from ..open_enum import OpenStrEnum


class DesktopStreamObject(OpenStrEnum):
    DESKTOP_STREAM = "desktop_stream"

    def __str__(self) -> str:
        return str(self.value)
