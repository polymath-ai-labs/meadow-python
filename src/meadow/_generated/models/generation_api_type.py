from ..open_enum import OpenStrEnum


class GenerationApiType(OpenStrEnum):
    COMPLETIONS = "completions"

    def __str__(self) -> str:
        return str(self.value)
