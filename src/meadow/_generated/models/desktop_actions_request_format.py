from ..open_enum import OpenStrEnum


class DesktopActionsRequestFormat(OpenStrEnum):
    JPEG = "jpeg"
    PNG = "png"

    def __str__(self) -> str:
        return str(self.value)
