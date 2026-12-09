from ..open_enum import OpenStrEnum


class MachineSecretObject(OpenStrEnum):
    MACHINE_SECRET = "machine_secret"

    def __str__(self) -> str:
        return str(self.value)
