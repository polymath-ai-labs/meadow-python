from ..open_enum import OpenStrEnum


class MachineEgressCapAction(OpenStrEnum):
    MACHINE_ENDED = "machine_ended"
    NETWORK_BLOCKED = "network_blocked"

    def __str__(self) -> str:
        return str(self.value)
