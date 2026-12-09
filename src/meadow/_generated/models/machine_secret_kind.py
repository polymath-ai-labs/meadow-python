from ..open_enum import OpenStrEnum


class MachineSecretKind(OpenStrEnum):
    MACHINE_SECRET_KIND_ENV = "env"
    MACHINE_SECRET_KIND_FILE = "file"

    def __str__(self) -> str:
        return str(self.value)
