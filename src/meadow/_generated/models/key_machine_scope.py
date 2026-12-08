from ..open_enum import OpenStrEnum


class KeyMachineScope(OpenStrEnum):
    OWN = "own"

    def __str__(self) -> str:
        return str(self.value)
