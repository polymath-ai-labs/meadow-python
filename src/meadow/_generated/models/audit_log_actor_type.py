from enum import StrEnum


class AuditLogActorType(StrEnum):
    API_KEY = "api_key"
    SESSION = "session"
    SYSTEM = "system"

    def __str__(self) -> str:
        return str(self.value)
