from ..open_enum import OpenStrEnum


class GetStarSlingUsageOrder(OpenStrEnum):
    ASC = "asc"
    DESC = "desc"

    def __str__(self) -> str:
        return str(self.value)
