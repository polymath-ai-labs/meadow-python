from ..open_enum import OpenStrEnum


class MachineEnvironmentObject(OpenStrEnum):
    MACHINE_ENVIRONMENT = "machine_environment"

    def __str__(self) -> str:
        return str(self.value)
