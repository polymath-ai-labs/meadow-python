from ..open_enum import OpenStrEnum


class GetDesktopScreenFormat(OpenStrEnum):
    JPEG = "jpeg"
    PNG = "png"

    def __str__(self) -> str:
        return str(self.value)
