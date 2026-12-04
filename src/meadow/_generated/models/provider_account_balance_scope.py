from ..open_enum import OpenStrEnum


class ProviderAccountBalanceScope(OpenStrEnum):
    PROVIDER_ACCOUNT = "provider_account"

    def __str__(self) -> str:
        return str(self.value)
