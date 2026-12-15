from ..open_enum import OpenStrEnum


class BYOCClaimStatus(OpenStrEnum):
    AMBIGUOUS = "ambiguous"
    CLAIMING = "claiming"
    PREPARED = "prepared"
    RUNNING = "running"
    STARTING = "starting"
    TERMINAL = "terminal"

    def __str__(self) -> str:
        return str(self.value)
