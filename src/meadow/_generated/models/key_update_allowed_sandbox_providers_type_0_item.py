from enum import StrEnum


class KeyUpdateAllowedSandboxProvidersType0Item(StrEnum):
    DAYTONA = "daytona"
    MODAL = "modal"

    def __str__(self) -> str:
        return str(self.value)
