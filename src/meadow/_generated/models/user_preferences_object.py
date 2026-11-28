from enum import StrEnum


class UserPreferencesObject(StrEnum):
    USER_PREFERENCES = "user_preferences"

    def __str__(self) -> str:
        return str(self.value)
