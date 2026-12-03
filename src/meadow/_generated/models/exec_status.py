from ..open_enum import OpenStrEnum


class ExecStatus(OpenStrEnum):
    EXITED = "exited"
    FAILED = "failed"
    KILLED = "killed"
    RUNNING = "running"
    TIMED_OUT = "timed_out"

    def __str__(self) -> str:
        return str(self.value)
