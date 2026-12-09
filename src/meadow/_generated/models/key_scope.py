from ..open_enum import OpenStrEnum


class KeyScope(OpenStrEnum):
    ADMIN = "admin"
    EGRESS_SECRETS = "egress_secrets"
    MACHINES = "machines"
    MACHINE_SECRETS = "machine_secrets"
    MODELS = "models"
    WORKLOAD_IDENTITY = "workload_identity"

    def __str__(self) -> str:
        return str(self.value)
