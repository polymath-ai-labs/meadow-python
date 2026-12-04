from ..open_enum import OpenStrEnum


class KeySandboxScope(OpenStrEnum):
    OWN = "own"

    def __str__(self) -> str:
        return str(self.value)
