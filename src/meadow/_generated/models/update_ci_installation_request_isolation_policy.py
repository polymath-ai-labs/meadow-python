from ..open_enum import OpenStrEnum


class UpdateCIInstallationRequestIsolationPolicy(OpenStrEnum):
    CONTAINER = "container"
    VM = "vm"

    def __str__(self) -> str:
        return str(self.value)
