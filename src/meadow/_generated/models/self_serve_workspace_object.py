from ..open_enum import OpenStrEnum


class SelfServeWorkspaceObject(OpenStrEnum):
    WORKSPACE = "workspace"

    def __str__(self) -> str:
        return str(self.value)
