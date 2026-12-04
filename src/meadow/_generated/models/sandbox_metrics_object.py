from ..open_enum import OpenStrEnum


class SandboxMetricsObject(OpenStrEnum):
    SANDBOX_METRICS = "sandbox_metrics"

    def __str__(self) -> str:
        return str(self.value)
