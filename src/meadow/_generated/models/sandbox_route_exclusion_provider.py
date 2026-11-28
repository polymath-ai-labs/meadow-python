from enum import StrEnum


class SandboxRouteExclusionProvider(StrEnum):
    DAYTONA = "daytona"
    MODAL = "modal"

    def __str__(self) -> str:
        return str(self.value)
