from ..open_enum import OpenStrEnum


class GetStarSlingTimeGroupBy(OpenStrEnum):
    AFTERBURNER = "afterburner"
    PROVIDER = "provider"
    TIER = "tier"

    def __str__(self) -> str:
        return str(self.value)
