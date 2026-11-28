from enum import StrEnum


class AccessRequestCreateNeeds(StrEnum):
    BOTH = "both"
    MODELS = "models"
    SANDBOXES = "sandboxes"

    def __str__(self) -> str:
        return str(self.value)
