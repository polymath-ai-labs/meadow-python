from ..open_enum import OpenStrEnum


class ImageCreatePreset(OpenStrEnum):
    WORKER = "worker"
    WORKER_UBUNTU_24_04 = "worker-ubuntu-24.04"

    def __str__(self) -> str:
        return str(self.value)
