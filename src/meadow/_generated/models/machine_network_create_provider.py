from ..open_enum import OpenStrEnum


class MachineNetworkCreateProvider(OpenStrEnum):
    DAYTONA = "daytona"
    MODAL = "modal"
    MUNITO = "munito"
    PRIMEINTELLECT = "primeintellect"

    def __str__(self) -> str:
        return str(self.value)
