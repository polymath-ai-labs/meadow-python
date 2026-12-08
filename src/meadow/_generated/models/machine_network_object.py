from ..open_enum import OpenStrEnum


class MachineNetworkObject(OpenStrEnum):
    MACHINE_NETWORK = "machine_network"

    def __str__(self) -> str:
        return str(self.value)
