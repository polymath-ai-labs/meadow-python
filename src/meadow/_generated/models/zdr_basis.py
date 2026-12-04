from ..open_enum import OpenStrEnum


class ZdrBasis(OpenStrEnum):
    ATTESTED = "attested"
    PROVIDER_DEFAULT = "provider_default"
    VERIFIED = "verified"

    def __str__(self) -> str:
        return str(self.value)
