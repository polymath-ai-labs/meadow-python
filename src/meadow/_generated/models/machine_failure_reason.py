from ..open_enum import OpenStrEnum


class MachineFailureReason(OpenStrEnum):
    ALL_PROVIDERS_FAILED = "all_providers_failed"
    BUILD_FAILED = "build_failed"
    IMAGE_PULL_FAILED = "image_pull_failed"
    INTERNAL = "internal"
    PROVIDER_LOST = "provider_lost"
    QUEUE_ADMISSION_REFUSED = "queue_admission_refused"
    QUEUE_TIMEOUT = "queue_timeout"
    TIMEOUT = "timeout"

    def __str__(self) -> str:
        return str(self.value)
