from ..open_enum import OpenStrEnum


class AuditLogActorType(OpenStrEnum):
    API_KEY = "api_key"
    SESSION = "session"
    SYSTEM = "system"

    def __str__(self) -> str:
        return str(self.value)
