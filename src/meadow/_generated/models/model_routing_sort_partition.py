from ..open_enum import OpenStrEnum


class ModelRoutingSortPartition(OpenStrEnum):
    MODEL = "model"
    NONE = "none"

    def __str__(self) -> str:
        return str(self.value)
