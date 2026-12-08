from ..open_enum import OpenStrEnum


class GetStarSlingUsageOrderBy(OpenStrEnum):
    COST = "cost"
    JOBS = "jobs"
    KEY = "key"
    MINUTES = "minutes"

    def __str__(self) -> str:
        return str(self.value)
