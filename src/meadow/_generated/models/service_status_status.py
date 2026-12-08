from ..open_enum import OpenStrEnum


class ServiceStatusStatus(OpenStrEnum):
    DATABASE_UNREACHABLE = "database_unreachable"
    OK = "ok"

    def __str__(self) -> str:
        return str(self.value)
