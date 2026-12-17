from ..open_enum import OpenStrEnum


class MachineRouteCostTier(OpenStrEnum):
    BALANCED = "balanced"
    CHEAP = "cheap"
    FAST = "fast"

    def __str__(self) -> str:
        return str(self.value)
