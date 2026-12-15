from ..open_enum import OpenStrEnum


class CIInstallationIsolationPolicy(OpenStrEnum):
    CONTAINER = "container"
    VM = "vm"

    def __str__(self) -> str:
        return str(self.value)
