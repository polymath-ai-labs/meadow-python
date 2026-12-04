from ..open_enum import OpenStrEnum


class ProviderKeyZDRAttestationWriteBasis(OpenStrEnum):
    ACCOUNT_SETTING = "account_setting"
    CONTRACT = "contract"
    PROVIDER_TERMS = "provider_terms"

    def __str__(self) -> str:
        return str(self.value)
