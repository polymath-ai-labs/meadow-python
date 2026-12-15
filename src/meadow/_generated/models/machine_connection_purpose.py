from ..open_enum import OpenStrEnum


class MachineConnectionPurpose(OpenStrEnum):
    ORCA = "orca"
    SSH = "ssh"
    T3 = "t3"

    def __str__(self) -> str:
        return str(self.value)
