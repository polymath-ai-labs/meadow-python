from ..open_enum import OpenStrEnum


class AlertDeliveryState(OpenStrEnum):
    ALERT_DELIVERY_STATE_ACTIVE = "active"
    ALERT_DELIVERY_STATE_MANAGED = "managed"
    ALERT_DELIVERY_STATE_MISSING_DESTINATION = "missing_destination"
    ALERT_DELIVERY_STATE_OFF = "off"
    ALERT_DELIVERY_STATE_PAUSED = "paused"
    ALERT_DELIVERY_STATE_UNAVAILABLE = "unavailable"

    def __str__(self) -> str:
        return str(self.value)
