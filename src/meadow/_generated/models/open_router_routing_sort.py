from ..open_enum import OpenStrEnum


class OpenRouterRoutingSort(OpenStrEnum):
    LATENCY = "latency"
    PRICE = "price"
    THROUGHPUT = "throughput"

    def __str__(self) -> str:
        return str(self.value)
