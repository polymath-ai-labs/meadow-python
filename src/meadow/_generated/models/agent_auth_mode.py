from ..open_enum import OpenStrEnum


class AgentAuthMode(OpenStrEnum):
    PERSONAL_API_KEY = "personal_api_key"
    PROJECT_RELAY = "project_relay"
    SUBSCRIPTION = "subscription"

    def __str__(self) -> str:
        return str(self.value)
