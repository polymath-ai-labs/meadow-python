from ..open_enum import OpenStrEnum


class MachineInterruptResponseObject(OpenStrEnum):
    MACHINE_INTERRUPT = "machine_interrupt"

    def __str__(self) -> str:
        return str(self.value)
