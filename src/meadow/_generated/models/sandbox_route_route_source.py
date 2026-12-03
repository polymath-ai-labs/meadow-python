from ..open_enum import OpenStrEnum


class SandboxRouteRouteSource(OpenStrEnum):
    AUTOMATIC = "automatic"
    PROJECT_DEFAULT = "project_default"
    PROJECT_SORT = "project_sort"
    REQUEST_ONLY = "request_only"
    REQUEST_ORDER = "request_order"
    REQUEST_SORT = "request_sort"

    def __str__(self) -> str:
        return str(self.value)
