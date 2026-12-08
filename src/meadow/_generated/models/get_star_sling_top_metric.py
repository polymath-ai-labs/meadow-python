from ..open_enum import OpenStrEnum


class GetStarSlingTopMetric(OpenStrEnum):
    COST = "cost"
    JOBS = "jobs"
    P95_DURATION = "p95-duration"
    P99_DURATION = "p99-duration"
    QUEUE_WAIT = "queue-wait"
    RUNNER_MINUTES = "runner-minutes"

    def __str__(self) -> str:
        return str(self.value)
