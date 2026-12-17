from ..open_enum import OpenStrEnum


class CustomApiKeyCredentialsAuth(OpenStrEnum):
    API_KEY = "api_key"

    def __str__(self) -> str:
        return str(self.value)
