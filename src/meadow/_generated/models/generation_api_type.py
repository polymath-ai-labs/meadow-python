from enum import StrEnum


class GenerationApiType(StrEnum):
    COMPLETIONS = "completions"

    def __str__(self) -> str:
        return str(self.value)
