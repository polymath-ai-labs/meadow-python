from ..open_enum import OpenStrEnum


class GenerationDataRegion(OpenStrEnum):
    GLOBAL = "global"

    def __str__(self) -> str:
        return str(self.value)
