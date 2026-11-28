from enum import StrEnum


class AuditLogObject(StrEnum):
    AUDIT_LOG = "audit_log"

    def __str__(self) -> str:
        return str(self.value)
