from ..open_enum import OpenStrEnum


class ProviderWebhookObject(OpenStrEnum):
    PROVIDER_WEBHOOK = "provider_webhook"

    def __str__(self) -> str:
        return str(self.value)
