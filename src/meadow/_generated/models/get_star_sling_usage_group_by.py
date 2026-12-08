from ..open_enum import OpenStrEnum


class GetStarSlingUsageGroupBy(OpenStrEnum):
    DAY = "day"
    JOB = "job"
    LABEL = "label"
    REPO = "repo"
    WORKFLOW = "workflow"

    def __str__(self) -> str:
        return str(self.value)
