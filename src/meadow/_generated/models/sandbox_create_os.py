from ..open_enum import OpenStrEnum


class SandboxCreateOs(OpenStrEnum):
    LINUX = "linux"
    MACOS = "macos"
    WINDOWS = "windows"

    def __str__(self) -> str:
        return str(self.value)
