from ..open_enum import OpenStrEnum


class MachineConversationStatus(OpenStrEnum):
    ERROR = "error"
    IDLE = "idle"
    INTERRUPTED = "interrupted"
    RUNNING = "running"

    def __str__(self) -> str:
        return str(self.value)
