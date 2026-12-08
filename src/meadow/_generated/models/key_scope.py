from ..open_enum import OpenStrEnum


class KeyScope(OpenStrEnum):
    ADMIN = "admin"
    EGRESS_SECRETS = "egress_secrets"
    MACHINES = "machines"
    MODELS = "models"
    WORKLOAD_IDENTITY = "workload_identity"

    def __str__(self) -> str:
        return str(self.value)
