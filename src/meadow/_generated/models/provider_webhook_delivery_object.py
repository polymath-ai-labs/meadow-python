from ..open_enum import OpenStrEnum


class ProviderWebhookDeliveryObject(OpenStrEnum):
    PROVIDER_WEBHOOK_DELIVERY = "provider_webhook_delivery"

    def __str__(self) -> str:
        return str(self.value)
