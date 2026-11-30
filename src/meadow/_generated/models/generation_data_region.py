from enum import StrEnum


class GenerationDataRegion(StrEnum):
    GLOBAL = "global"

    def __str__(self) -> str:
        return str(self.value)
