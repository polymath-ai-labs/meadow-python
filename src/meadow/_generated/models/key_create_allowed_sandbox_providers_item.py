from enum import StrEnum


class KeyCreateAllowedSandboxProvidersItem(StrEnum):
    DAYTONA = "daytona"
    MODAL = "modal"

    def __str__(self) -> str:
        return str(self.value)
