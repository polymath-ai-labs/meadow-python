from ..open_enum import OpenStrEnum


class ListStarSlingJobsAfterburner(OpenStrEnum):
    ENGAGED = "engaged"
    NOT_ENGAGED = "not-engaged"

    def __str__(self) -> str:
        return str(self.value)
