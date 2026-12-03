from ..open_enum import OpenStrEnum


class UserPreferencesObject(OpenStrEnum):
    USER_PREFERENCES = "user_preferences"

    def __str__(self) -> str:
        return str(self.value)
