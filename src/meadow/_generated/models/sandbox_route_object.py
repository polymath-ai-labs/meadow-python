from ..open_enum import OpenStrEnum


class SandboxRouteObject(OpenStrEnum):
    SANDBOX_ROUTE = "sandbox_route"

    def __str__(self) -> str:
        return str(self.value)
