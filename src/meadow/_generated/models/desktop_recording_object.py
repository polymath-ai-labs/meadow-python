from ..open_enum import OpenStrEnum


class DesktopRecordingObject(OpenStrEnum):
    DESKTOP_RECORDING = "desktop_recording"

    def __str__(self) -> str:
        return str(self.value)
