from ..open_enum import OpenStrEnum


class AccessRequestCreateNeeds(OpenStrEnum):
    BOTH = "both"
    MODELS = "models"
    SANDBOXES = "sandboxes"

    def __str__(self) -> str:
        return str(self.value)
