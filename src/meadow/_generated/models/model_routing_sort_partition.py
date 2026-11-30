from enum import StrEnum


class ModelRoutingSortPartition(StrEnum):
    MODEL = "model"
    NONE = "none"

    def __str__(self) -> str:
        return str(self.value)
