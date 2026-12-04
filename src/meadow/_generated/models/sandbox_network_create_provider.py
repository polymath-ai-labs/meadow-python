from ..open_enum import OpenStrEnum


class SandboxNetworkCreateProvider(OpenStrEnum):
    DAYTONA = "daytona"
    MODAL = "modal"
    PRIMEINTELLECT = "primeintellect"

    def __str__(self) -> str:
        return str(self.value)
