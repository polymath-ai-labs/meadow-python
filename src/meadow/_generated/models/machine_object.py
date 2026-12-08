from ..open_enum import OpenStrEnum


class MachineObject(OpenStrEnum):
    MACHINE = "machine"

    def __str__(self) -> str:
        return str(self.value)
