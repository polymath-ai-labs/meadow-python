from enum import StrEnum


class SandboxRoutingSort(StrEnum):
    LATENCY = "latency"
    PRICE = "price"

    def __str__(self) -> str:
        return str(self.value)
