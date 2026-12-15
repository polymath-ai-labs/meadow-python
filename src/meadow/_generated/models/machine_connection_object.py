from ..open_enum import OpenStrEnum


class MachineConnectionObject(OpenStrEnum):
    MACHINE_CONNECTION = "machine_connection"

    def __str__(self) -> str:
        return str(self.value)
