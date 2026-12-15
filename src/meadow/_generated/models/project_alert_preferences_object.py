from ..open_enum import OpenStrEnum


class ProjectAlertPreferencesObject(OpenStrEnum):
    PROJECT_ALERT_PREFERENCES = "project_alert_preferences"

    def __str__(self) -> str:
        return str(self.value)
