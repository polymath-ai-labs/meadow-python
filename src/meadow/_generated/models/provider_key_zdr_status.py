from ..open_enum import OpenStrEnum


class ProviderKeyZDRStatus(OpenStrEnum):
    ATTESTED = "attested"
    CONTRADICTED = "contradicted"
    NOT_ELIGIBLE = "not_eligible"
    PROVIDER_DEFAULT = "provider_default"
    VERIFIED = "verified"

    def __str__(self) -> str:
        return str(self.value)
