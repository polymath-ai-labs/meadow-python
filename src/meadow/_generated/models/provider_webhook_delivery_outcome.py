from ..open_enum import OpenStrEnum


class ProviderWebhookDeliveryOutcome(OpenStrEnum):
    AFTER_END = "after_end"
    APPLIED = "applied"
    DUPLICATE = "duplicate"
    OUT_OF_ORDER = "out_of_order"
    UNKNOWN_MACHINE = "unknown_machine"

    def __str__(self) -> str:
        return str(self.value)
