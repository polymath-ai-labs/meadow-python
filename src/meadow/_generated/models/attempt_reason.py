from ..open_enum import OpenStrEnum


class AttemptReason(OpenStrEnum):
    AUTH_FAILED = "auth_failed"
    BUILD_FAILED = "build_failed"
    CONVERSION_REFUSED = "conversion_refused"
    IMAGE_PULL_FAILED = "image_pull_failed"
    INVALID_REQUEST = "invalid_request"
    MAX_PER_PROVIDER = "max_per_provider"
    NO_CAPACITY = "no_capacity"
    NO_PROVIDER_KEY = "no_provider_key"
    PROVIDER_KEY_LIMITED = "provider_key_limited"
    PROVIDER_LOST = "provider_lost"
    QUOTA_EXCEEDED = "quota_exceeded"
    RATE_LIMITED = "rate_limited"
    REFUSED = "refused"
    SERVED = "served"
    TIMEOUT = "timeout"
    UNSUPPORTED = "unsupported"
    VENDOR_ERROR = "vendor_error"

    def __str__(self) -> str:
        return str(self.value)
