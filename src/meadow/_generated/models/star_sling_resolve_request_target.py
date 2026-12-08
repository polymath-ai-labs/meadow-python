from ..open_enum import OpenStrEnum


class StarSlingResolveRequestTarget(OpenStrEnum):
    ATTEMPT = "attempt"
    JOB = "job"
    RUN = "run"

    def __str__(self) -> str:
        return str(self.value)
