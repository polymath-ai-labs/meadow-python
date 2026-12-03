from ..open_enum import OpenStrEnum


class MeObject(OpenStrEnum):
    ME = "me"

    def __str__(self) -> str:
        return str(self.value)
