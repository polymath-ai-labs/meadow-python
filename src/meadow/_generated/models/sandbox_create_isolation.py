from ..open_enum import OpenStrEnum


class SandboxCreateIsolation(OpenStrEnum):
    CONTAINER = "container"
    GVISOR = "gvisor"
    VM = "vm"

    def __str__(self) -> str:
        return str(self.value)
