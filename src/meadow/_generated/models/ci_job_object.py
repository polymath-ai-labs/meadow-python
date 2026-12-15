from ..open_enum import OpenStrEnum


class CIJobObject(OpenStrEnum):
    CI_JOB = "ci_job"

    def __str__(self) -> str:
        return str(self.value)
