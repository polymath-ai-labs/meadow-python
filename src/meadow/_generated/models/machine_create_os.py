from ..open_enum import OpenStrEnum


class MachineCreateOs(OpenStrEnum):
    LINUX = "linux"
    MACOS = "macos"
    WINDOWS = "windows"

    def __str__(self) -> str:
        return str(self.value)
