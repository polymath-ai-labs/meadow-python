from ..open_enum import OpenStrEnum


class AlertCategory(OpenStrEnum):
    ALERT_CATEGORY_CI = "ci"
    ALERT_CATEGORY_CREDENTIALS = "credentials"
    ALERT_CATEGORY_MACHINE = "machine"
    ALERT_CATEGORY_PRESSURE = "pressure"
    ALERT_CATEGORY_SECURITY = "security"
    ALERT_CATEGORY_SPEND = "spend"

    def __str__(self) -> str:
        return str(self.value)
