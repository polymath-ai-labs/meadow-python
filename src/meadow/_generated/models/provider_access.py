from ..open_enum import OpenStrEnum


class ProviderAccess(OpenStrEnum):
    DIRECT = "direct"
    NOT_ALLOWED = "not_allowed"
    UNAVAILABLE = "unavailable"

    def __str__(self) -> str:
        return str(self.value)
