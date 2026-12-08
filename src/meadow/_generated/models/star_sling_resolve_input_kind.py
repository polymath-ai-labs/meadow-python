from ..open_enum import OpenStrEnum


class StarSlingResolveInputKind(OpenStrEnum):
    ATTEMPT = "attempt"
    BARE = "bare"
    JOB = "job"
    RUN = "run"
    RUNNER = "runner"
    RUN_ATTEMPT = "run_attempt"

    def __str__(self) -> str:
        return str(self.value)
