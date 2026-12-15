from ..open_enum import OpenStrEnum


class CIProviderPolicyMode(OpenStrEnum):
    ALL_ENABLED = "all_enabled"
    ONLY = "only"
    PROJECT_ROUTING = "project_routing"

    def __str__(self) -> str:
        return str(self.value)
