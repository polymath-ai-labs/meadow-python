from ..open_enum import OpenStrEnum


class SandboxWorkloadIdentityMode(OpenStrEnum):
    E2B_TOKENS = "e2b_tokens"
    MODAL_OIDC = "modal_oidc"

    def __str__(self) -> str:
        return str(self.value)
