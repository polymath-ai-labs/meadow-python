from ..open_enum import OpenStrEnum


class MachineEnvironmentRepoObject(OpenStrEnum):
    MACHINE_ENVIRONMENT_REPO = "machine_environment_repo"

    def __str__(self) -> str:
        return str(self.value)
