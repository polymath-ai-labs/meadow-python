from ..open_enum import OpenStrEnum


class ModalEnvironmentRole(OpenStrEnum):
    CONTRIBUTOR = "contributor"
    CUSTOM = "custom"
    VIEWER = "viewer"

    def __str__(self) -> str:
        return str(self.value)
