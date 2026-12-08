from ..open_enum import OpenStrEnum


class AccessRequestCreateNeeds(OpenStrEnum):
    BOTH = "both"
    MACHINES = "machines"
    MODELS = "models"

    def __str__(self) -> str:
        return str(self.value)
