from ..open_enum import OpenStrEnum


class CIJobSize(OpenStrEnum):
    GPU = "gpu"
    L = "l"
    M = "m"
    MACOS = "macos"
    S = "s"

    def __str__(self) -> str:
        return str(self.value)
