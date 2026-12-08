from ..open_enum import OpenStrEnum


class ProviderWebhookProvider(OpenStrEnum):
    E2B = "e2b"

    def __str__(self) -> str:
        return str(self.value)
