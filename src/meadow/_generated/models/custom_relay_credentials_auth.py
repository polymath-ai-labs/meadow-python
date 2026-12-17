from ..open_enum import OpenStrEnum


class CustomRelayCredentialsAuth(OpenStrEnum):
    XAI_RELAY_TOKEN = "xai_relay_token"

    def __str__(self) -> str:
        return str(self.value)
