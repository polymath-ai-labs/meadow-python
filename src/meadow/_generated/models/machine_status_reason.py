from ..open_enum import OpenStrEnum


class MachineStatusReason(OpenStrEnum):
    ALWAYS_ON_ACCOUNT_DISABLED = "always_on_account_disabled"
    ALWAYS_ON_BUDGET = "always_on_budget"
    ALWAYS_ON_KEY_DISABLED = "always_on_key_disabled"
    ALWAYS_ON_KEY_EXPIRED = "always_on_key_expired"
    ALWAYS_ON_KEY_REVOKED = "always_on_key_revoked"
    ALWAYS_ON_SPEND_LIMIT = "always_on_spend_limit"
    CANCELLED_WHILE_QUEUED = "cancelled_while_queued"
    IDLE = "idle"
    SPEND_LIMIT = "spend_limit"

    def __str__(self) -> str:
        return str(self.value)
