from ..open_enum import OpenStrEnum


class DashboardMachineRunResultCleanupStatus(OpenStrEnum):
    FAILED = "failed"
    KEPT = "kept"
    REMOVED = "removed"
    TERMINATING = "terminating"

    def __str__(self) -> str:
        return str(self.value)
