from ..open_enum import OpenStrEnum


class CIJobSize(OpenStrEnum):
    L = "l"
    M = "m"
    S = "s"

    def __str__(self) -> str:
        return str(self.value)
