from ..open_enum import OpenStrEnum


class ProviderAccountFactsObject(OpenStrEnum):
    PROVIDER_ACCOUNT_FACTS = "provider.account_facts"

    def __str__(self) -> str:
        return str(self.value)
