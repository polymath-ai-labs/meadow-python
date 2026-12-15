from ..open_enum import OpenStrEnum


class MachineRouteCandidateIsolation(OpenStrEnum):
    CONTAINER = "container"
    GVISOR = "gvisor"
    HOST = "host"
    VM = "vm"

    def __str__(self) -> str:
        return str(self.value)
