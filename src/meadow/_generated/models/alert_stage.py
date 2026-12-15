from ..open_enum import OpenStrEnum


class AlertStage(OpenStrEnum):
    ALERT_STAGE_GA = "ga"
    ALERT_STAGE_PREVIEW = "preview"

    def __str__(self) -> str:
        return str(self.value)
