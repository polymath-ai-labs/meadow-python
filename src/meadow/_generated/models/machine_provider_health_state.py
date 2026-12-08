from ..open_enum import OpenStrEnum


class MachineProviderHealthState(OpenStrEnum):
    CLOSED = "closed"
    HALF_OPEN = "half_open"
    OPEN = "open"

    def __str__(self) -> str:
        return str(self.value)
