from ..open_enum import OpenStrEnum


class ModelObject(OpenStrEnum):
    MODEL = "model"

    def __str__(self) -> str:
        return str(self.value)
