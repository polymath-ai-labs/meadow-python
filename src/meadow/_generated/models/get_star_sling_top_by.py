from ..open_enum import OpenStrEnum


class GetStarSlingTopBy(OpenStrEnum):
    BRANCH = "branch"
    JOB = "job"
    LABEL = "label"
    REPO = "repo"
    WORKFLOW = "workflow"

    def __str__(self) -> str:
        return str(self.value)
