from ..open_enum import OpenStrEnum


class CreateCIInstallationRequestIsolationPolicy(OpenStrEnum):
    CONTAINER = "container"
    VM = "vm"

    def __str__(self) -> str:
        return str(self.value)
