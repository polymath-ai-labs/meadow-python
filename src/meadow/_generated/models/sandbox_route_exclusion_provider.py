from ..open_enum import OpenStrEnum


class SandboxRouteExclusionProvider(OpenStrEnum):
    DAYTONA = "daytona"
    E2B = "e2b"
    MODAL = "modal"

    def __str__(self) -> str:
        return str(self.value)
