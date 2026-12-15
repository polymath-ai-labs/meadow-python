from ..open_enum import OpenStrEnum


class BYOCNodeApprovedOs(OpenStrEnum):
    LINUX = "linux"
    MACOS = "macos"

    def __str__(self) -> str:
        return str(self.value)
