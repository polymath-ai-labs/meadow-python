from enum import StrEnum


class SandboxRoutingOnlyItem(StrEnum):
    DAYTONA = "daytona"
    MODAL = "modal"

    def __str__(self) -> str:
        return str(self.value)
