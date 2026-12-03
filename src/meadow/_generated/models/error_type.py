from ..open_enum import OpenStrEnum


class ErrorType(OpenStrEnum):
    ALL_PROVIDERS_FAILED = "all_providers_failed"
    CONFLICT = "conflict"
    FORBIDDEN = "forbidden"
    INSUFFICIENT_QUOTA = "insufficient_quota"
    INTERNAL = "internal"
    INVALID_REQUEST = "invalid_request"
    NOT_FOUND = "not_found"
    NO_PROVIDER_KEY = "no_provider_key"
    PROVIDER_ERROR = "provider_error"
    RATE_LIMITED = "rate_limited"
    UNAUTHORIZED = "unauthorized"
    UNAVAILABLE = "unavailable"

    def __str__(self) -> str:
        return str(self.value)
