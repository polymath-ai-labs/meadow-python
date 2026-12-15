from ..open_enum import OpenStrEnum


class BYOCClaimObject(OpenStrEnum):
    BYOC_CLAIM = "byoc_claim"

    def __str__(self) -> str:
        return str(self.value)
