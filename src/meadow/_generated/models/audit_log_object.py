from ..open_enum import OpenStrEnum


class AuditLogObject(OpenStrEnum):
    AUDIT_LOG = "audit_log"

    def __str__(self) -> str:
        return str(self.value)
