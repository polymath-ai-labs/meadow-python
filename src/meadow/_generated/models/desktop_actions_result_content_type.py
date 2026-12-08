from ..open_enum import OpenStrEnum


class DesktopActionsResultContentType(OpenStrEnum):
    IMAGEJPEG = "image/jpeg"
    IMAGEPNG = "image/png"

    def __str__(self) -> str:
        return str(self.value)
