from ..open_enum import OpenStrEnum


class MachineConnectionClosedObject(OpenStrEnum):
    MACHINE_CONNECTION_CLOSED = "machine_connection_closed"

    def __str__(self) -> str:
        return str(self.value)
