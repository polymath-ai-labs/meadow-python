from enum import StrEnum


class SandboxRouteObject(StrEnum):
    SANDBOX_ROUTE = "sandbox_route"

    def __str__(self) -> str:
        return str(self.value)
