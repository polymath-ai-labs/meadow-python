from ..open_enum import OpenStrEnum


class AnthropicErrorType(OpenStrEnum):
    ERROR = "error"

    def __str__(self) -> str:
        return str(self.value)
