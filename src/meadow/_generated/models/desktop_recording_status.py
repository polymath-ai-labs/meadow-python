from ..open_enum import OpenStrEnum


class DesktopRecordingStatus(OpenStrEnum):
    COMPLETED = "completed"
    FAILED = "failed"
    RECORDING = "recording"

    def __str__(self) -> str:
        return str(self.value)
