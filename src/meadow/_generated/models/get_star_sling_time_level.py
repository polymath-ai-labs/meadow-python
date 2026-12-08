from ..open_enum import OpenStrEnum


class GetStarSlingTimeLevel(OpenStrEnum):
    ATTEMPT = "attempt"
    JOB = "job"
    REPO = "repo"
    RUN = "run"

    def __str__(self) -> str:
        return str(self.value)
