from enum import StrEnum


class SandboxRouteRouteSource(StrEnum):
    AUTOMATIC = "automatic"
    PROJECT_DEFAULT = "project_default"
    REQUEST_ONLY = "request_only"
    REQUEST_ORDER = "request_order"

    def __str__(self) -> str:
        return str(self.value)
