from ..open_enum import OpenStrEnum


class ImageBuildStatus(OpenStrEnum):
    BUILDING = "building"
    FAILED = "failed"
    READY = "ready"

    def __str__(self) -> str:
        return str(self.value)
