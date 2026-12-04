from ..open_enum import OpenStrEnum


class OpenAIErrorErrorType(OpenStrEnum):
    INSUFFICIENT_QUOTA = "insufficient_quota"
    INVALID_REQUEST_ERROR = "invalid_request_error"
    RATE_LIMIT_ERROR = "rate_limit_error"
    SERVER_ERROR = "server_error"
    SERVICE_UNAVAILABLE_ERROR = "service_unavailable_error"

    def __str__(self) -> str:
        return str(self.value)
