from enum import StrEnum


class SandboxProviderType0(StrEnum):
    DAYTONA = "daytona"
    MODAL = "modal"

    def __str__(self) -> str:
        return str(self.value)
