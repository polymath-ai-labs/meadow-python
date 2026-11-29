from enum import StrEnum


class SandboxRouteSort(StrEnum):
    LATENCY = "latency"
    PRICE = "price"

    def __str__(self) -> str:
        return str(self.value)
