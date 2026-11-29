from enum import StrEnum


class SandboxCostCostStatus(StrEnum):
    PRICE_UNKNOWN = "price_unknown"
    PROVIDER_REPORTED = "provider_reported"

    def __str__(self) -> str:
        return str(self.value)
