from ..open_enum import OpenStrEnum


class KeyScope(OpenStrEnum):
    ADMIN = "admin"
    MODELS = "models"
    SANDBOXES = "sandboxes"

    def __str__(self) -> str:
        return str(self.value)
