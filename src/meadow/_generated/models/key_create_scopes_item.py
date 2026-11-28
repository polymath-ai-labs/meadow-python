from enum import StrEnum


class KeyCreateScopesItem(StrEnum):
    ADMIN = "admin"
    MODELS = "models"
    SANDBOXES = "sandboxes"

    def __str__(self) -> str:
        return str(self.value)
