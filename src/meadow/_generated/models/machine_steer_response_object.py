from ..open_enum import OpenStrEnum


class MachineSteerResponseObject(OpenStrEnum):
    MACHINE_STEER = "machine_steer"

    def __str__(self) -> str:
        return str(self.value)
