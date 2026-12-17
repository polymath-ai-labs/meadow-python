from ..open_enum import OpenStrEnum


class AgentCredentialVerificationStatus(OpenStrEnum):
    ORG_DISABLED = "org_disabled"
    RATE_LIMITED = "rate_limited"
    REVOKED = "revoked"
    UNVERIFIED = "unverified"
    VALID = "valid"

    def __str__(self) -> str:
        return str(self.value)
