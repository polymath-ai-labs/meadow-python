from ..open_enum import OpenStrEnum


class SandboxMetricsSource(OpenStrEnum):
    GUEST = "guest"
    PROVIDER = "provider"

    def __str__(self) -> str:
        return str(self.value)
